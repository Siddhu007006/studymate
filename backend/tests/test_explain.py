"""Tests for the concept explanation endpoint."""

from fastapi.testclient import TestClient

from app.models.responses import ExplanationResponse


VALID_EXPLANATION_RESPONSE = ExplanationResponse(
    topic="Binary Search Tree",
    explanation="A binary search tree is a data structure where each node has at most two children.",
    analogy="Think of it like a dictionary where words are arranged alphabetically.",
    example="Inserting 5 into an empty tree creates a root node with value 5.",
    key_takeaways=["Left children are smaller", "Right children are larger"],
    common_mistakes=["Forgetting to balance the tree"],
)


def test_explain_success(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_EXPLANATION_RESPONSE
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Binary Search Tree", "difficulty": "beginner"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["topic"] == "Binary Search Tree"
    assert "explanation" in data
    assert "analogy" in data
    assert "example" in data
    assert isinstance(data["key_takeaways"], list)
    assert isinstance(data["common_mistakes"], list)
    mock_ai_service.assert_awaited_once()


def test_explain_default_difficulty(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_EXPLANATION_RESPONSE
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Recursion"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_explain_ai_timeout(client: TestClient, mock_ai_service):
    from app.core.exceptions import AITimeoutError
    mock_ai_service.side_effect = AITimeoutError()
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Binary Search", "difficulty": "intermediate"},
    )
    assert response.status_code == 504


def test_explain_ai_service_unavailable(client: TestClient, mock_ai_service):
    from app.core.exceptions import AIServiceUnavailableError
    mock_ai_service.side_effect = AIServiceUnavailableError()
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Binary Search", "difficulty": "advanced"},
    )
    assert response.status_code == 503


def test_explain_invalid_ai_response(client: TestClient, mock_ai_service):
    from app.core.exceptions import InvalidAIResponseError
    mock_ai_service.side_effect = InvalidAIResponseError()
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Binary Search", "difficulty": "beginner"},
    )
    assert response.status_code == 502
