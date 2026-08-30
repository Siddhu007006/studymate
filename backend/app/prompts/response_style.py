"""Centralized response-style instruction layer.

Maps each ResponseStyle to a concise instruction that adjusts the
presentation and educational emphasis of the AI output without
changing the fundamental task. Feature prompts combine their own
system instruction with the style instruction returned here.
"""

from enum import Enum


class ResponseStyle(str, Enum):
    quick_revision = "quick_revision"
    detailed_learning = "detailed_learning"
    exam_preparation = "exam_preparation"


_STYLE_INSTRUCTIONS: dict[ResponseStyle, str] = {
    ResponseStyle.quick_revision: (
        "Present the response for quick revision. Be concise and focused. "
        "Emphasize key facts, definitions, and important points. "
        "Avoid unnecessary explanation or elaboration. "
        "Optimize for fast recall and scanning."
    ),
    ResponseStyle.detailed_learning: (
        "Present the response for detailed learning. Be more explanatory. "
        "Use step-by-step reasoning where appropriate. "
        "Prefer examples and intuitive explanations. "
        "Optimize for understanding rather than brevity."
    ),
    ResponseStyle.exam_preparation: (
        "Present the response for exam preparation. "
        "Focus on exam-relevant information. "
        "Prioritize definitions, important concepts, likely points to remember, "
        "common mistakes, and recall-friendly explanations. "
        "Keep the output structured and practical."
    ),
}


def get_style_instruction(style: ResponseStyle) -> str:
    """Return the concise instruction text for a given response style."""
    return _STYLE_INSTRUCTIONS[style]
