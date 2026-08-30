"""Answer improvement endpoint."""

from fastapi import APIRouter

from app.models.requests import ImproveRequest
from app.models.responses import ImproveResponse
from app.services.improve_service import improve_answer

router = APIRouter()


@router.post("/improve", response_model=ImproveResponse, tags=["Improve"])
async def improve(request: ImproveRequest) -> ImproveResponse:
    """Improve a student's answer while preserving the original meaning.

    Returns the improved answer along with strengths, improvements made,
    and any technical corrections applied.
    """
    return await improve_answer(
        question=request.question,
        answer=request.answer,
        response_style=request.response_style,
    )
