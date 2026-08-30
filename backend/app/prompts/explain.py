"""Prompt construction for the concept explanation feature."""

SYSTEM_INSTRUCTION = (
    "You are an expert academic tutor skilled at explaining complex concepts in simple terms. "
    "Your task is to explain a concept at a level appropriate to the student's understanding. "
    "Prioritize clarity, accuracy, and relatability. "
    "Use analogies that connect new concepts to everyday experiences. "
    "Do not hallucinate facts. If you are unsure about a detail, keep the explanation general rather than specific."
)

TASK_INSTRUCTION = (
    "Explain the requested topic at the specified difficulty level.\n\n"
    "Requirements:\n"
    "- The explanation should be tailored to the requested level (beginner, intermediate, or advanced).\n"
    "- The analogy should make the concept relatable and easy to remember.\n"
    "- The example should be concrete and illustrate the concept in action.\n"
    "- Key takeaways should be 3-6 concise points.\n"
    "- Common mistakes should be 2-5 frequent misunderstandings students have.\n"
    "- Use clear, student-friendly language appropriate to the level."
)

OUTPUT_SCHEMA = (
    "Return your response as a JSON object with exactly this structure:\n"
    "{\n"
    '  "topic": "The topic being explained",\n'
    '  "explanation": "A thorough explanation of the concept.",\n'
    '  "analogy": "A relatable everyday analogy.",\n'
    '  "example": "A concrete example illustrating the concept.",\n'
    '  "key_takeaways": ["Takeaway 1", "Takeaway 2"],\n'
    '  "common_mistakes": ["Mistake 1", "Mistake 2"]\n'
    "}\n"
    "Return only the JSON object. Do not include markdown formatting or extra text."
)


def build_explain_prompt(topic: str, difficulty: str, style_instruction: str) -> str:
    """Build the full user prompt for concept explanation."""
    return (
        f"{TASK_INSTRUCTION}\n\n"
        f"{style_instruction}\n\n"
        f"Topic to explain: {topic}\n"
        f"Explanation level: {difficulty}\n\n"
        f"{OUTPUT_SCHEMA}"
    )
