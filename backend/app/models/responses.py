"""Pydantic response models for all API endpoints."""

from typing import Any, List, Union

from pydantic import BaseModel, Field, model_validator


class ImportantTerm(BaseModel):
    term: str = Field(..., description="An important term from the notes.")
    definition: str = Field(..., description="A concise definition of the term.")


class SummaryResponse(BaseModel):
    summary: str = Field(..., description="A concise summary of the notes.")
    key_points: List[str] = Field(..., description="Key points extracted from the notes.")
    important_terms: List[ImportantTerm] = Field(
        ..., description="Important terms and their definitions."
    )
    revision_tips: List[str] = Field(..., description="Tips for revising the material.")


class QuizQuestion(BaseModel):
    question: str = Field(..., description="The quiz question text.")
    options: List[str] = Field(
        ..., min_length=4, max_length=4, description="Exactly four answer options."
    )
    correct_answer: str = Field(..., description="The correct answer (must match one option).")
    explanation: str = Field(..., description="Why the correct answer is right.")

    @model_validator(mode="after")
    def validate_correct_answer_matches_option(self) -> "QuizQuestion":
        if self.correct_answer not in self.options:
            raise ValueError("correct_answer must exactly match one of the options.")
        return self


class QuizResponse(BaseModel):
    questions: List[QuizQuestion] = Field(..., description="Generated quiz questions.")


class ExplanationResponse(BaseModel):
    topic: str = Field(..., description="The topic that was explained.")
    explanation: str = Field(..., description="The main explanation of the concept.")
    analogy: str = Field(..., description="A relatable analogy for the concept.")
    example: str = Field(..., description="A concrete example illustrating the concept.")
    key_takeaways: List[str] = Field(..., description="Key points to remember.")
    common_mistakes: List[str] = Field(..., description="Common mistakes to avoid.")


class ImproveResponse(BaseModel):
    improved_answer: str = Field(..., description="The improved version of the answer.")
    strengths: List[str] = Field(..., description="Strengths of the original answer.")
    improvements: List[str] = Field(..., description="Areas that were improved.")
    technical_corrections: List[str] = Field(
        ..., description="Technical corrections made to the answer."
    )


class HealthResponse(BaseModel):
    status: str = Field(..., description="Health status of the service.")
    service: str = Field(..., description="Name of the service.")


class ErrorResponse(BaseModel):
    error: "ErrorDetail"


class ErrorDetail(BaseModel):
    code: str = Field(..., description="Machine-readable error code.")
    message: str = Field(..., description="Human-readable error message.")
    details: Union[dict, List[dict[str, Any]]] = Field(
        default_factory=dict, description="Additional error details."
    )


# Fix forward reference
ErrorResponse.model_rebuild()
