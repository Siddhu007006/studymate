"""Tests for the response_style field across all four AI endpoints."""

from fastapi.testclient import TestClient

from app.models.responses import (
    ExplanationResponse,
    ImproveResponse,
    QuizResponse,
    QuizQuestion,
    SummaryResponse,
)

VALID_SUMMARY = SummaryResponse(
    summary="Test summary.",
    key_points=["Point 1"],
    important_terms=[{"term": "Term", "definition": "Def"}],
    revision_tips=["Tip 1"],
)

VALID_QUIZ = QuizResponse(
    questions=[
        QuizQuestion(
            question="Test question?",
            options=["A", "B", "C", "D"],
            correct_answer="A",
            explanation="Because A is correct.",
        )
    ]
)

VALID_EXPLANATION = ExplanationResponse(
    topic="Test Topic",
    explanation="Explanation.",
    analogy="Analogy.",
    example="Example.",
    key_takeaways=["Takeaway 1"],
    common_mistakes=["Mistake 1"],
)

VALID_IMPROVE = ImproveResponse(
    improved_answer="Improved answer.",
    strengths=["Good effort"],
    improvements=["Better grammar"],
    technical_corrections=[],
)

# ---------------------------------------------------------------------------
# Summarize
# ---------------------------------------------------------------------------


def test_summarize_no_response_style_defaults(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_SUMMARY
    response = client.post(
        "/api/v1/summarize", json={"content": "Some biology notes."}
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_summarize_quick_revision(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_SUMMARY
    response = client.post(
        "/api/v1/summarize",
        json={"content": "Some biology notes.", "response_style": "quick_revision"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_summarize_detailed_learning(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_SUMMARY
    response = client.post(
        "/api/v1/summarize",
        json={"content": "Some biology notes.", "response_style": "detailed_learning"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_summarize_exam_preparation(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_SUMMARY
    response = client.post(
        "/api/v1/summarize",
        json={"content": "Some biology notes.", "response_style": "exam_preparation"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_summarize_invalid_response_style(client: TestClient, mock_ai_service):
    response = client.post(
        "/api/v1/summarize",
        json={"content": "Some biology notes.", "response_style": "invalid_style"},
    )
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "INVALID_INPUT"


# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------


def test_quiz_no_response_style_defaults(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_QUIZ
    response = client.post("/api/v1/quiz", json={"content": "Some notes."})
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_quiz_quick_revision(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_QUIZ
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes.", "response_style": "quick_revision"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_quiz_exam_preparation(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_QUIZ
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes.", "response_style": "exam_preparation"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_quiz_invalid_response_style(client: TestClient, mock_ai_service):
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes.", "response_style": "bogus"},
    )
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "INVALID_INPUT"


# ---------------------------------------------------------------------------
# Explain
# ---------------------------------------------------------------------------


def test_explain_no_response_style_defaults(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_EXPLANATION
    response = client.post("/api/v1/explain", json={"topic": "Recursion"})
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_explain_quick_revision(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_EXPLANATION
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Recursion", "response_style": "quick_revision"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_explain_detailed_learning(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_EXPLANATION
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Recursion", "response_style": "detailed_learning"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_explain_exam_preparation(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_EXPLANATION
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Recursion", "response_style": "exam_preparation"},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_explain_invalid_response_style(client: TestClient, mock_ai_service):
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Recursion", "response_style": "nope"},
    )
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "INVALID_INPUT"


# ---------------------------------------------------------------------------
# Improve
# ---------------------------------------------------------------------------


def test_improve_no_response_style_defaults(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_IMPROVE
    response = client.post(
        "/api/v1/improve",
        json={"question": "What is gravity?", "answer": "It pulls things down."},
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_improve_quick_revision(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_IMPROVE
    response = client.post(
        "/api/v1/improve",
        json={
            "question": "What is gravity?",
            "answer": "It pulls things down.",
            "response_style": "quick_revision",
        },
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_improve_exam_preparation(client: TestClient, mock_ai_service):
    mock_ai_service.return_value = VALID_IMPROVE
    response = client.post(
        "/api/v1/improve",
        json={
            "question": "What is gravity?",
            "answer": "It pulls things down.",
            "response_style": "exam_preparation",
        },
    )
    assert response.status_code == 200
    mock_ai_service.assert_awaited_once()


def test_improve_invalid_response_style(client: TestClient, mock_ai_service):
    response = client.post(
        "/api/v1/improve",
        json={
            "question": "What is gravity?",
            "answer": "It pulls things down.",
            "response_style": "wrong",
        },
    )
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "INVALID_INPUT"
