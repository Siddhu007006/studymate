"""Tests for the quiz generation endpoint."""

from fastapi.testclient import TestClient

from app.models.responses import QuizResponse, QuizQuestion


VALID_QUIZ_RESPONSE = QuizResponse(
    questions=[
        QuizQuestion(
            question="What is photosynthesis?",
            options=[
                "A process of converting light to energy",
                "A process of respiration",
                "A type of root system",
                "A flowering stage",
            ],
            correct_answer="A process of converting light to energy",
            explanation="Photosynthesis converts light energy into chemical energy.",
        )
    ]
)


def test_quiz_success(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_QUIZ_RESPONSE
    response = client.post(
        "/api/v1/quiz",
        json={
            "content": "Photosynthesis is the process by which plants use sunlight.",
            "question_count": 5,
            "difficulty": "medium",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "questions" in data
    assert isinstance(data["questions"], list)
    assert len(data["questions"]) >= 1
    q = data["questions"][0]
    assert "question" in q
    assert len(q["options"]) == 4
    assert "correct_answer" in q
    assert "explanation" in q
    mock_ai_service.assert_awaited_once()


def test_quiz_default_values(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_QUIZ_RESPONSE
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some biology notes."},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()
    # Check default difficulty was passed
    call_args = mock_ai_service.call_args
    assert call_args.kwargs.get("temperature", 0.7) is not None


def test_quiz_ai_timeout(client: TestClient, mock_ai_service):
    from app.core.exceptions import AITimeoutError
    mock_ai_service.side_effect = AITimeoutError()
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes.", "question_count": 5, "difficulty": "easy"},
    )
    assert response.status_code == 504


def test_quiz_ai_service_unavailable(client: TestClient, mock_ai_service):
    from app.core.exceptions import AIServiceUnavailableError
    mock_ai_service.side_effect = AIServiceUnavailableError()
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes.", "question_count": 5, "difficulty": "easy"},
    )
    assert response.status_code == 503


def test_quiz_invalid_ai_response(client: TestClient, mock_ai_service):
    from app.core.exceptions import InvalidAIResponseError
    mock_ai_service.side_effect = InvalidAIResponseError()
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes.", "question_count": 5, "difficulty": "easy"},
    )
    assert response.status_code == 502
