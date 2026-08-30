"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path
from typing import List

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


# Resolve .env relative to this file, regardless of working directory
_ENV_FILE = Path(__file__).resolve().parent.parent.parent / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(_ENV_FILE),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Gemini configuration
    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.6-flash"  # stable, always-available model for new & existing keys

    # Application environment
    environment: str = "development"
    log_level: str = "INFO"

    # CORS
    allowed_origins: str = "http://localhost:5173,http://localhost:3000,http://localhost:3001"

    # Request configuration — 0 means no timeout (wait as long as Gemini needs)
    request_timeout_seconds: int = 0
    max_retries: int = 3

    # Input limits
    max_content_length: int = 200000
    max_topic_length: int = 500
    max_answer_length: int = 10000
    max_question_length: int = 2000
    min_quiz_questions: int = 1
    max_quiz_questions: int = 20

    # App metadata
    app_title: str = "StudyMate AI"
    app_version: str = "1.0.0"

    @field_validator("gemini_api_key")
    @classmethod
    def validate_api_key(cls, v: str) -> str:
        # Empty is allowed during import for tests; startup enforces non-empty.
        return v

    @property
    def cors_origins(self) -> List[str]:
        if not self.allowed_origins:
            return []
        return [
            origin.strip()
            for origin in self.allowed_origins.split(",")
            if origin.strip()
        ]

    @property
    def is_production(self) -> bool:
        return self.environment.lower() == "production"


@lru_cache
def get_settings() -> Settings:
    return Settings()
