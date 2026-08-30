"""Prompt construction for the answer improvement feature."""

SYSTEM_INSTRUCTION = (
    "You are an expert academic tutor and examiner. "
    "Your task is to improve a student's answer to a question while preserving their original meaning. "
    "Improve grammar, clarity, structure, technical accuracy, and completeness. "
    "Do not hallucinate facts merely to make the answer longer. "
    "If the original answer is fundamentally incorrect, note the correction in technical_corrections "
    "but still provide an improved version that addresses the question properly."
)

TASK_INSTRUCTION = (
    "Below is a question and a student's answer. Improve the answer.\n\n"
    "Requirements:\n"
    "- The improved_answer should preserve the student's original meaning and intent.\n"
    "- Fix grammar, improve clarity, and organize the structure logically.\n"
    "- Correct any technical inaccuracies.\n"
    "- Ensure the answer is complete but do not pad it with fabricated information.\n"
    "- strengths: list what the student did well (2-5 items).\n"
    "- improvements: list what was improved and why (2-5 items).\n"
    "- technical_corrections: list any factual or technical errors corrected (0-5 items; empty if none).\n"
    "- If there are no technical corrections, return an empty list for that field."
)

OUTPUT_SCHEMA = (
    "Return your response as a JSON object with exactly this structure:\n"
    "{\n"
    '  "improved_answer": "The improved version of the answer.",\n'
    '  "strengths": ["Strength 1", "Strength 2"],\n'
    '  "improvements": ["Improvement 1", "Improvement 2"],\n'
    '  "technical_corrections": ["Correction 1"]\n'
    "}\n"
    "Return only the JSON object. Do not include markdown formatting or extra text."
)


def build_improve_prompt(question: str, answer: str, style_instruction: str) -> str:
    """Build the full user prompt for answer improvement."""
    return (
        f"{TASK_INSTRUCTION}\n\n"
        f"{style_instruction}\n\n"
        f"{OUTPUT_SCHEMA}\n\n"
        f"Question:\n{question}\n\n"
        f"Student's answer:\n{answer}"
    )
