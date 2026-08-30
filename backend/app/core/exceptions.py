"""Custom exceptions and centralized error handling for the application."""

from typing import Any, Dict, Optional


class AppError(Exception):
    """Base application error with an HTTP status code and machine-readable code."""

    status_code: int = 500
    error_code: str = "INTERNAL_ERROR"
    message: str = "An unexpected error occurred."

    def __init__(
        self,
        message: Optional[str] = None,
        *,
        error_code: Optional[str] = None,
        status_code: Optional[int] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        self.message = message or self.message
        self.error_code = error_code or self.error_code
        self.status_code = status_code or self.status_code
        self.details = details or {}
        super().__init__(self.message)


class ConfigurationError(AppError):
    status_code = 500
    error_code = "CONFIGURATION_ERROR"
    message = "The application is not properly configured."


class ValidationError(AppError):
    status_code = 422
    error_code = "INVALID_INPUT"
    message = "The provided input is invalid."


class ContentTooLargeError(AppError):
    status_code = 400
    error_code = "CONTENT_TOO_LARGE"
    message = "The provided content exceeds the maximum allowed length."


class AIServiceUnavailableError(AppError):
    status_code = 503
    error_code = "AI_SERVICE_UNAVAILABLE"
    message = "The AI service is temporarily unavailable. Please try again."


class AITimeoutError(AppError):
    status_code = 504
    error_code = "AI_TIMEOUT"
    message = "The AI service took too long to respond. Please try again."


class AIRateLimitError(AppError):
    status_code = 429
    error_code = "AI_RATE_LIMITED"
    message = "The AI service rate limit has been reached. Please try again later."


class InvalidAIResponseError(AppError):
    status_code = 502
    error_code = "INVALID_AI_RESPONSE"
    message = "The AI service returned an invalid or malformed response."


class AIAuthenticationError(AppError):
    status_code = 503
    error_code = "AI_AUTH_ERROR"
    message = "The AI service could not authenticate the request."
