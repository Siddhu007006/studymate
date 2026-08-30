"""Quiz generation feature service."""

from app.models.responses import QuizResponse
from app.prompts.response_style import ResponseStyle, get_style_instruction
from app.prompts.quiz import (
    SYSTEM_INSTRUCTION,
    build_quiz_prompt,
)
from app.services.ai_service import ai_service


async def generate_quiz(
    content: str,
    question_count: int,
    difficulty: str,
    response_style: ResponseStyle = ResponseStyle.detailed_learning,
) -> QuizResponse:
    """Generate a multiple-choice quiz from student notes."""
    style_instruction = get_style_instruction(response_style)
    prompt = build_quiz_prompt(content, question_count, difficulty, style_instruction)
    return await ai_service.generate_structured(
        prompt=prompt,
        system_instruction=SYSTEM_INSTRUCTION,
        response_model=QuizResponse,
        temperature=0.7,
    )
