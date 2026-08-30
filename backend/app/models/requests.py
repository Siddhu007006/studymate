"""Pydantic request models for all API endpoints."""

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, field_validator

from app.core.config import get_settings
from app.prompts.response_style import ResponseStyle


class DifficultyLevel(str, Enum):
    easy = "easy"
    medium = "medium"
    hard = "hard"


class ExplanationLevel(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"


class SummarizeRequest(BaseModel):
    content: str = Field(..., description="Student notes or content to summarize.")
    response_style: ResponseStyle = Field(
        default=ResponseStyle.detailed_learning,
        description="How the AI response should be presented.",
    )

    @field_validator("content")
    @classmethod
    def validate_content_field(cls, v: str) -> str:
        settings = get_settings()
        if v is None:
            raise ValueError("Content is required.")
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("Content must not be empty.")
        if len(trimmed) > settings.max_content_length:
            raise ValueError(
                f"Content exceeds the maximum length of {settings.max_content_length} characters."
            )
        return trimmed


class QuizRequest(BaseModel):
    content: str = Field(..., description="Student notes to generate quiz questions from.")
    question_count: int = Field(
        default=10, ge=1, le=20, description="Number of quiz questions (1-20)."
    )
    difficulty: DifficultyLevel = Field(
        default=DifficultyLevel.medium, description="Quiz difficulty level."
    )
    response_style: ResponseStyle = Field(
        default=ResponseStyle.detailed_learning,
        description="How the AI response should be presented.",
    )

    @field_validator("content")
    @classmethod
    def validate_content_field(cls, v: str) -> str:
        settings = get_settings()
        if v is None:
            raise ValueError("Content is required.")
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("Content must not be empty.")
        if len(trimmed) > settings.max_content_length:
            raise ValueError(
                f"Content exceeds the maximum length of {settings.max_content_length} characters."
            )
        return trimmed


class ExplainRequest(BaseModel):
    topic: str = Field(..., description="The concept or topic to explain.")
    difficulty: ExplanationLevel = Field(
        default=ExplanationLevel.beginner, description="Explanation depth level."
    )
    response_style: ResponseStyle = Field(
        default=ResponseStyle.detailed_learning,
        description="How the AI response should be presented.",
    )

    @field_validator("topic")
    @classmethod
    def validate_topic_field(cls, v: str) -> str:
        settings = get_settings()
        if v is None:
            raise ValueError("Topic is required.")
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("Topic must not be empty.")
        if len(trimmed) > settings.max_topic_length:
            raise ValueError(
                f"Topic exceeds the maximum length of {settings.max_topic_length} characters."
            )
        return trimmed


class ImproveRequest(BaseModel):
    question: str = Field(..., description="The original exam or assignment question.")
    answer: str = Field(..., description="The student's original answer to improve.")
    response_style: ResponseStyle = Field(
        default=ResponseStyle.detailed_learning,
        description="How the AI response should be presented.",
    )

    @field_validator("question")
    @classmethod
    def validate_question_field(cls, v: str) -> str:
        settings = get_settings()
        if v is None:
            raise ValueError("Question is required.")
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("Question must not be empty.")
        if len(trimmed) > settings.max_question_length:
            raise ValueError(
                f"Question exceeds the maximum length of {settings.max_question_length} characters."
            )
        return trimmed

    @field_validator("answer")
    @classmethod
    def validate_answer_field(cls, v: str) -> str:
        settings = get_settings()
        if v is None:
            raise ValueError("Answer is required.")
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("Answer must not be empty.")
        if len(trimmed) > settings.max_answer_length:
            raise ValueError(
                f"Answer exceeds the maximum length of {settings.max_answer_length} characters."
            )
        return trimmed
