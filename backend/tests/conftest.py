"""Pytest configuration and shared fixtures."""

import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    """FastAPI test client with a fake API key set."""
    with patch.dict("os.environ", {"GEMINI_API_KEY": "test-key", "GEMINI_MODEL": "gemini-2.0-flash"}):
        # Clear cached settings so the new env vars take effect
        from app.core.config import get_settings
        get_settings.cache_clear()
        from app.main import create_app
        app = create_app()
        with TestClient(app) as c:
            yield c


@pytest.fixture
def mock_ai_service():
    """Patch the AI service's generate_structured method."""
    with patch("app.services.ai_service.ai_service.generate_structured", new_callable=AsyncMock) as mock:
        yield mock


def make_gemini_response(text: str):
    """Create a mock Gemini response object with a .text property."""
    response = MagicMock()
    response.text = text
    response.candidates = []
    return response
