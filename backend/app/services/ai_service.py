"""Centralized AI service abstraction for Gemini integration.

Architecture:
    Route -> Feature Service -> AIService -> Gemini

This module owns:
    - Gemini client initialization
    - Model configuration
    - Sending prompts with structured output
    - Timeout handling
    - Retry with exponential backoff
    - AI-related exception translation
"""

import asyncio
import json
import re
from typing import Type, TypeVar

from google import genai
from google.genai import types as genai_types
from pydantic import BaseModel, ValidationError

from app.core.config import get_settings
from app.core.exceptions import (
    AIAuthenticationError,
    AIRateLimitError,
    AIServiceUnavailableError,
    AITimeoutError,
    InvalidAIResponseError,
)
from app.core.logging import get_logger

logger = get_logger("app.services.ai_service")

T = TypeVar("T", bound=BaseModel)

# Exception strings used by the google-genai SDK for common failure modes.
_RATE_LIMIT_MARKERS = ("429", "RESOURCE_EXHAUSTED", "rate limit")
_AUTH_MARKERS = ("401", "403", "API_KEY", "PERMISSION_DENIED", "UNAUTHENTICATED")
_TIMEOUT_MARKERS = ("504", "DEADLINE_EXCEEDED", "timeout", "timed out")


class AIService:
    """Wraps the Gemini client and provides structured-output generation with retries."""

    def __init__(self) -> None:
        self._settings = get_settings()
        self._client: genai.Client | None = None

    @property
    def client(self) -> genai.Client:
        """Lazily initialize the Gemini client, enforcing API key presence."""
        if self._client is None:
            if not self._settings.gemini_api_key:
                raise AIAuthenticationError(
                    "GEMINI_API_KEY is not configured. Set it in the environment or .env file."
                )
            self._client = genai.Client(api_key=self._settings.gemini_api_key)
        return self._client

    async def generate_structured(
        self,
        prompt: str,
        system_instruction: str,
        response_model: Type[T],
        *,
        temperature: float = 0.7,
    ) -> T:
        """Call Gemini with a JSON schema and parse the result into a Pydantic model.

        Retries transient failures (timeouts, rate limits, service errors) with
        exponential backoff. Validation errors and auth errors are NOT retried.
        """
        config = genai_types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=temperature,
            response_mime_type="application/json",
            # google-genai 1.x accepts the Pydantic model class itself; it converts
            # it to a schema (raw model_json_schema() dicts with $defs are rejected).
            response_schema=response_model,
        )

        last_error: Exception | None = None
        max_retries = self._settings.max_retries

        for attempt in range(1, max_retries + 1):
            try:
                logger.info(
                    "AI request started | attempt=%d model=%s",
                    attempt,
                    self._settings.gemini_model,
                )
                response = await self._call_gemini(prompt, config)
                return self._parse_response(response, response_model)

            except (InvalidAIResponseError, ValidationError) as exc:
                # Malformed model output — retrying won't help if the schema is hard
                # for the model, but a transient parse hiccup might recover. We retry
                # these a limited number of times since the model may produce valid
                # JSON on a second attempt.
                logger.warning(
                    "AI response parse failed | attempt=%d error=%s",
                    attempt,
                    str(exc)[:200],
                )
                last_error = exc
                if attempt < max_retries:
                    await self._backoff(attempt)
                    continue
                raise InvalidAIResponseError(
                    "The AI service returned a response that could not be parsed."
                ) from exc

            except (AITimeoutError, AIRateLimitError, AIServiceUnavailableError) as exc:
                logger.warning(
                    "AI transient failure | attempt=%d code=%s",
                    attempt,
                    exc.error_code,
                )
                last_error = exc
                if attempt < max_retries:
                    await self._backoff(attempt)
                    continue
                raise

            except AIAuthenticationError:
                raise

            except Exception as exc:
                # Unexpected error — classify and raise
                classified = self._classify_exception(exc)
                logger.error(
                    "AI unexpected error | attempt=%d type=%s",
                    attempt,
                    type(exc).__name__,
                )
                if isinstance(classified, (AITimeoutError, AIRateLimitError, AIServiceUnavailableError)):
                    last_error = classified
                    if attempt < max_retries:
                        await self._backoff(attempt)
                        continue
                raise classified from exc

        # Should not reach here, but guard against logic errors
        raise AIServiceUnavailableError(
            "AI service failed after all retry attempts."
        ) from last_error

    async def _call_gemini(
        self,
        prompt: str,
        config: genai_types.GenerateContentConfig,
    ) -> genai_types.GenerateContentResponse:
        """Make the actual async call to Gemini with model fallback and optional timeout handling.

        When request_timeout_seconds is 0 (the default), there is no timeout —
        we wait as long as Gemini needs. If a configured model is deprecated or
        unavailable for the current API key (404 / NOT_FOUND), we automatically
        fall back to verified alternative models.
        """
        timeout = self._settings.request_timeout_seconds

        # Candidate models to try in order: user's configured model, then known stable fallbacks
        configured_model = self._settings.gemini_model or "gemini-3.6-flash"
        candidate_models = [configured_model]
        for fallback in ("gemini-3.6-flash", "gemini-2.5-flash"):
            if fallback not in candidate_models:
                candidate_models.append(fallback)

        last_exc: Exception | None = None
        for model in candidate_models:
            coro = self.client.aio.models.generate_content(
                model=model,
                contents=prompt,
                config=config,
            )
            try:
                if timeout and timeout > 0:
                    response = await asyncio.wait_for(coro, timeout=timeout)
                else:
                    response = await coro

                if model != configured_model:
                    logger.warning(
                        "Configured model %s unavailable; succeeded using fallback model %s",
                        configured_model,
                        model,
                    )
                return response
            except asyncio.TimeoutError as exc:
                raise AITimeoutError(
                    "The AI service did not respond within the timeout period."
                ) from exc
            except Exception as exc:
                msg = str(exc).upper()
                if "404" in msg or "NOT_FOUND" in msg or "NO LONGER AVAILABLE" in msg:
                    logger.warning(
                        "Model %s not available (%s); attempting fallback",
                        model,
                        str(exc)[:150],
                    )
                    last_exc = exc
                    continue
                raise self._classify_exception(exc) from exc

        raise self._classify_exception(last_exc or Exception("No candidate Gemini models were available."))

    def _parse_response(
        self,
        response: genai_types.GenerateContentResponse,
        response_model: Type[T],
    ) -> T:
        """Parse the Gemini response into the Pydantic model.

        The SDK with response_schema set should return valid JSON, but we
        defensively handle raw text, markdown-wrapped JSON, and empty responses.
        """
        if response is None:
            raise InvalidAIResponseError("The AI service returned an empty response.")

        text = ""
        try:
            text = response.text
        except Exception:
            # response.text can raise if the response was blocked or has no parts
            pass

        if not text:
            # Check for blocked content
            try:
                candidates = response.candidates
                if candidates and candidates[0].finish_reason:
                    reason = str(candidates[0].finish_reason)
                    raise InvalidAIResponseError(
                        f"The AI service returned no content (finish_reason: {reason})."
                    )
            except InvalidAIResponseError:
                raise
            except Exception:
                pass
            raise InvalidAIResponseError("The AI service returned an empty response.")

        # Clean markdown code fences if present
        cleaned = self._strip_code_fences(text)

        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError as exc:
            raise InvalidAIResponseError(
                "The AI service returned non-JSON content."
            ) from exc

        try:
            return response_model.model_validate(data)
        except ValidationError as exc:
            raise InvalidAIResponseError(
                "The AI service returned JSON that does not match the expected schema."
            ) from exc

    @staticmethod
    def _strip_code_fences(text: str) -> str:
        """Remove markdown ```json ... ``` fences if the model added them."""
        stripped = text.strip()
        # Match ```json\n...\n``` or ```\n...\n```
        fence_pattern = r"^```(?:json)?\s*\n(.*?)\n```\s*$"
        match = re.match(fence_pattern, stripped, re.DOTALL)
        if match:
            return match.group(1).strip()
        return stripped

    @staticmethod
    async def _backoff(attempt: int) -> None:
        """Exponential backoff: 1s, 2s, 4s, ..."""
        delay = 2 ** (attempt - 1)
        logger.info("Backing off before retry | delay=%ds", delay)
        await asyncio.sleep(delay)

    @staticmethod
    def _classify_exception(exc: Exception) -> Exception:
        """Classify a raw SDK exception into our app exceptions."""
        msg = str(exc).upper()

        if any(marker in msg for marker in _RATE_LIMIT_MARKERS):
            return AIRateLimitError(
                "The AI service rate limit has been reached. Please try again later."
            )
        if any(marker in msg for marker in _AUTH_MARKERS):
            return AIAuthenticationError(
                "The AI service could not authenticate the request. Please check your GEMINI_API_KEY."
            )
        if any(marker in msg for marker in _TIMEOUT_MARKERS):
            return AITimeoutError(
                "The AI service took too long to respond. Please try again."
            )
        if "404" in msg or "NOT_FOUND" in msg or "NO LONGER AVAILABLE" in msg:
            return AIServiceUnavailableError(
                f"The AI model is not available for this API key: {exc}"
            )
        # Default: treat as service unavailable
        return AIServiceUnavailableError(
            f"The AI service is temporarily unavailable: {exc}"
        )


# Singleton instance for the app
ai_service = AIService()
