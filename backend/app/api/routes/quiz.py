"""Quiz generation endpoint."""

from fastapi import APIRouter

from app.models.requests import QuizRequest
from app.models.responses import QuizResponse
from app.services.quiz_service import generate_quiz

router = APIRouter()


@router.post("/quiz", response_model=QuizResponse, tags=["Quiz"])
async def quiz(request: QuizRequest) -> QuizResponse:
    """Generate a multiple-choice quiz from student notes.

    Each question has exactly four options, one correct answer, and an
    explanation. The number of questions (1-20) and difficulty level
    (easy, medium, hard) are configurable.
    """
    return await generate_quiz(
        content=request.content,
        question_count=request.question_count,
        difficulty=request.difficulty.value,
        response_style=request.response_style,
    )
