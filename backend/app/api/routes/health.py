"""Health check endpoint."""

from fastapi import APIRouter

from app.models.responses import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check() -> HealthResponse:
    """Check the health of the backend service.

    This endpoint does NOT require the Gemini API and is safe for
    load-balancer and container health checks.
    """
    return HealthResponse(status="ok", service="studymate-backend")
