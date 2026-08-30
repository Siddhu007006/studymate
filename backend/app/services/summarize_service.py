"""Summarization feature service."""

from app.models.responses import SummaryResponse
from app.prompts.response_style import ResponseStyle, get_style_instruction
from app.prompts.summarize import (
    SYSTEM_INSTRUCTION,
    build_summarize_prompt,
)
from app.services.ai_service import ai_service


async def summarize_content(
    content: str, response_style: ResponseStyle = ResponseStyle.detailed_learning
) -> SummaryResponse:
    """Generate a structured summary of student notes."""
    style_instruction = get_style_instruction(response_style)
    prompt = build_summarize_prompt(content, style_instruction)
    return await ai_service.generate_structured(
        prompt=prompt,
        system_instruction=SYSTEM_INSTRUCTION,
        response_model=SummaryResponse,
        temperature=0.5,
    )
