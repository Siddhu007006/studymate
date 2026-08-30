"""Tests for input validation across all endpoints."""

from fastapi.testclient import TestClient

from app.core.config import get_settings


def test_summarize_empty_content(client: TestClient):
    response = client.post("/api/v1/summarize", json={"content": ""})
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "INVALID_INPUT"


def test_summarize_whitespace_content(client: TestClient):
    response = client.post("/api/v1/summarize", json={"content": "   \n\t  "})
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "INVALID_INPUT"


def test_summarize_missing_content(client: TestClient):
    response = client.post("/api/v1/summarize", json={})
    assert response.status_code == 422


def test_summarize_content_too_large(client: TestClient):
    settings = get_settings()
    response = client.post(
        "/api/v1/summarize",
        json={"content": "a" * (settings.max_content_length + 1)},
    )
    assert response.status_code == 422


def test_quiz_invalid_difficulty(client: TestClient):
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes", "difficulty": "impossible"},
    )
    assert response.status_code == 422


def test_quiz_question_count_too_low(client: TestClient):
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes", "question_count": 0},
    )
    assert response.status_code == 422


def test_quiz_question_count_too_high(client: TestClient):
    response = client.post(
        "/api/v1/quiz",
        json={"content": "Some notes", "question_count": 25},
    )
    assert response.status_code == 422


def test_quiz_empty_content(client: TestClient):
    response = client.post("/api/v1/quiz", json={"content": ""})
    assert response.status_code == 422


def test_explain_empty_topic(client: TestClient):
    response = client.post("/api/v1/explain", json={"topic": ""})
    assert response.status_code == 422


def test_explain_whitespace_topic(client: TestClient):
    response = client.post("/api/v1/explain", json={"topic": "   "})
    assert response.status_code == 422


def test_explain_invalid_difficulty(client: TestClient):
    response = client.post(
        "/api/v1/explain",
        json={"topic": "Binary Search", "difficulty": "expert"},
    )
    assert response.status_code == 422


def test_explain_topic_too_long(client: TestClient):
    settings = get_settings()
    response = client.post(
        "/api/v1/explain",
        json={"topic": "a" * (settings.max_topic_length + 1)},
    )
    assert response.status_code == 422


def test_improve_empty_question(client: TestClient):
    response = client.post(
        "/api/v1/improve",
        json={"question": "", "answer": "Some answer"},
    )
    assert response.status_code == 422


def test_improve_empty_answer(client: TestClient):
    response = client.post(
        "/api/v1/improve",
        json={"question": "Some question", "answer": ""},
    )
    assert response.status_code == 422


def test_improve_missing_fields(client: TestClient):
    response = client.post("/api/v1/improve", json={"question": "Some question"})
    assert response.status_code == 422
