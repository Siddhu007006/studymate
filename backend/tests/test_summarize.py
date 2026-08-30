"""Tests for the note summarization endpoint."""

from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from app.models.responses import SummaryResponse


VALID_SUMMARY_RESPONSE = SummaryResponse(
    summary="The notes cover photosynthesis.",
    key_points=["Plants use sunlight", "Chlorophyll absorbs light"],
    important_terms=[
        {"term": "Photosynthesis", "definition": "Process of converting light to energy."}
    ],
    revision_tips=["Review the light-dependent reactions"],
)


def test_summarize_success(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_SUMMARY_RESPONSE
    response = client.post(
        "/api/v1/summarize",
        json={"content": "Photosynthesis is the process by which plants use sunlight."},
    )
    assert response.status_code == 200
    data = response.json()
    assert "summary" in data
    assert "key_points" in data
    assert "important_terms" in data
    assert "revision_tips" in data
    assert isinstance(data["key_points"], list)
    assert isinstance(data["important_terms"], list)
    assert isinstance(data["revision_tips"], list)
    mock_ai_service.assert_awaited_once()


def test_summarize_ai_timeout(client: TestClient, mock_ai_service):
    from app.core.exceptions import AITimeoutError
    mock_ai_service.side_effect = AITimeoutError()
    response = client.post("/api/v1/summarize", json={"content": "Some notes here."})
    assert response.status_code == 504
    assert response.json()["error"]["code"] == "AI_TIMEOUT"


def test_summarize_ai_service_unavailable(client: TestClient, mock_ai_service):
    from app.core.exceptions import AIServiceUnavailableError
    mock_ai_service.side_effect = AIServiceUnavailableError()
    response = client.post("/api/v1/summarize", json={"content": "Some notes here."})
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "AI_SERVICE_UNAVAILABLE"


def test_summarize_ai_rate_limited(client: TestClient, mock_ai_service):
    from app.core.exceptions import AIRateLimitError
    mock_ai_service.side_effect = AIRateLimitError()
    response = client.post("/api/v1/summarize", json={"content": "Some notes here."})
    assert response.status_code == 429
    assert response.json()["error"]["code"] == "AI_RATE_LIMITED"


def test_summarize_invalid_ai_response(client: TestClient, mock_ai_service):
    from app.core.exceptions import InvalidAIResponseError
    mock_ai_service.side_effect = InvalidAIResponseError()
    response = client.post("/api/v1/summarize", json={"content": "Some notes here."})
    assert response.status_code == 502
    assert response.json()["error"]["code"] == "INVALID_AI_RESPONSE"


def test_summarize_internal_error(client: TestClient, mock_ai_service):
    mock_ai_service.side_effect = Exception("Unexpected error")
    response = client.post("/api/v1/summarize", json={"content": "Some notes here."})
    assert response.status_code == 500
    assert response.json()["error"]["code"] == "INTERNAL_ERROR"
    # Ensure no stack trace leaked
    assert "Unexpected error" not in response.json()["error"]["message"]
