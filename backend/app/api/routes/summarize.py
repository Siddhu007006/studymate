"""Note summarization endpoint."""

from fastapi import APIRouter

from app.models.requests import SummarizeRequest
from app.models.responses import SummaryResponse
from app.services.summarize_service import summarize_content

router = APIRouter()


@router.post("/summarize", response_model=SummaryResponse, tags=["Summarize"])
async def summarize(request: SummarizeRequest) -> SummaryResponse:
    """Summarize student notes into a structured, exam-useful format.

    Returns a concise summary, key points, important terms with definitions,
    and revision tips derived from the provided notes.
    """
    return await summarize_content(
        request.content, request.response_style
    )
