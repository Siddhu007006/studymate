"""Tests for the answer improvement endpoint."""

from fastapi.testclient import TestClient

from app.models.responses import ImproveResponse


VALID_IMPROVE_RESPONSE = ImproveResponse(
    improved_answer="Photosynthesis is the process by which plants convert light energy into chemical energy.",
    strengths=["Correctly identified the main concept"],
    improvements=["Improved sentence structure", "Added technical precision"],
    technical_corrections=["Changed 'food' to 'chemical energy'"],
)


def test_improve_success(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_IMPROVE_RESPONSE
    response = client.post(
        "/api/v1/improve",
        json={
            "question": "What is photosynthesis?",
            "answer": "Photosynthesis is how plants make food from sunlight.",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "improved_answer" in data
    assert isinstance(data["strengths"], list)
    assert isinstance(data["improvements"], list)
    assert isinstance(data["technical_corrections"], list)
    mock_ai_service.assert_awaited_once()


def test_improve_ai_timeout(client: TestClient, mock_ai_service):
    from app.core.exceptions import AITimeoutError
    mock_ai_service.side_effect = AITimeoutError()
    response = client.post(
        "/api/v1/improve",
        json={"question": "What is gravity?", "answer": "Gravity pulls things down."},
    )
    assert response.status_code == 504


def test_improve_ai_service_unavailable(client: TestClient, mock_ai_service):
    from app.core.exceptions import AIServiceUnavailableError
    mock_ai_service.side_effect = AIServiceUnavailableError()
    response = client.post(
        "/api/v1/improve",
        json={"question": "What is gravity?", "answer": "Gravity pulls things down."},
    )
    assert response.status_code == 503


def test_improve_ai_rate_limited(client: TestClient, mock_ai_service):
    from app.core.exceptions import AIRateLimitError
    mock_ai_service.side_effect = AIRateLimitError()
    response = client.post(
        "/api/v1/improve",
        json={"question": "What is gravity?", "answer": "Gravity pulls things down."},
    )
    assert response.status_code == 429


def test_improve_invalid_ai_response(client: TestClient, mock_ai_service):
    from app.core.exceptions import InvalidAIResponseError
    mock_ai_service.side_effect = InvalidAIResponseError()
    response = client.post(
        "/api/v1/improve",
        json={"question": "What is gravity?", "answer": "Gravity pulls things down."},
    )
    assert response.status_code == 502
