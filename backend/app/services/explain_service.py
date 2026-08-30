"""Concept explanation feature service."""

from app.models.responses import ExplanationResponse
from app.prompts.response_style import ResponseStyle, get_style_instruction
from app.prompts.explain import (
    SYSTEM_INSTRUCTION,
    build_explain_prompt,
)
from app.services.ai_service import ai_service


async def explain_concept(
    topic: str,
    difficulty: str,
    response_style: ResponseStyle = ResponseStyle.detailed_learning,
) -> ExplanationResponse:
    """Generate a structured explanation of a concept."""
    style_instruction = get_style_instruction(response_style)
    prompt = build_explain_prompt(topic, difficulty, style_instruction)
    return await ai_service.generate_structured(
        prompt=prompt,
        system_instruction=SYSTEM_INSTRUCTION,
        response_model=ExplanationResponse,
        temperature=0.6,
    )
