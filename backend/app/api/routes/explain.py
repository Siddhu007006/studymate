"""Concept explanation endpoint."""

from fastapi import APIRouter

from app.models.requests import ExplainRequest
from app.models.responses import ExplanationResponse
from app.services.explain_service import explain_concept

router = APIRouter()


@router.post("/explain", response_model=ExplanationResponse, tags=["Explain"])
async def explain(request: ExplainRequest) -> ExplanationResponse:
    """Explain a concept at a specified difficulty level.

    Returns a structured explanation with an analogy, concrete example,
    key takeaways, and common mistakes to avoid.
    """
    return await explain_concept(
        topic=request.topic,
        difficulty=request.difficulty.value,
        response_style=request.response_style,
    )
