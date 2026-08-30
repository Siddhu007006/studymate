"""Answer improvement feature service."""

from app.models.responses import ImproveResponse
from app.prompts.response_style import ResponseStyle, get_style_instruction
from app.prompts.improve import (
    SYSTEM_INSTRUCTION,
    build_improve_prompt,
)
from app.services.ai_service import ai_service


async def improve_answer(
    question: str,
    answer: str,
    response_style: ResponseStyle = ResponseStyle.detailed_learning,
) -> ImproveResponse:
    """Improve a student's answer while preserving original meaning."""
    style_instruction = get_style_instruction(response_style)
    prompt = build_improve_prompt(question, answer, style_instruction)
    return await ai_service.generate_structured(
        prompt=prompt,
        system_instruction=SYSTEM_INSTRUCTION,
        response_model=ImproveResponse,
        temperature=0.4,
    )
