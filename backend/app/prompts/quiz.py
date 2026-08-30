"""Prompt construction for the quiz generation feature."""

SYSTEM_INSTRUCTION = (
    "You are an expert exam writer and academic tutor. "
    "Your task is to generate multiple-choice quiz questions from student-provided notes. "
    "Do not introduce facts that are not supported by the notes. "
    "Every question must have exactly four options with one correct answer. "
    "Each question must include a clear explanation of why the correct answer is right. "
    "If the notes contain insufficient information to generate the requested number of questions, "
    "generate as many valid questions as possible from the available material."
)

TASK_INSTRUCTION = (
    "Read the student's notes below and generate multiple-choice quiz questions.\n\n"
    "Requirements:\n"
    "- Generate the specified number of questions at the specified difficulty.\n"
    "- Every question must have exactly four options labeled A, B, C, D content.\n"
    "- The correct_answer must exactly match one of the four options.\n"
    "- The explanation should clarify why the correct answer is right and why others are wrong.\n"
    "- Questions should test understanding, not just memorization.\n"
    "- Do not hallucinate information not present in the notes."
)

OUTPUT_SCHEMA = (
    "Return your response as a JSON object with exactly this structure:\n"
    "{\n"
    '  "questions": [\n'
    "    {\n"
    '      "question": "The question text",\n'
    '      "options": ["Option A text", "Option B text", "Option C text", "Option D text"],\n'
    '      "correct_answer": "The exact text of the correct option",\n'
    '      "explanation": "Why the correct answer is right."\n'
    "    }\n"
    "  ]\n"
    "}\n"
    "Return only the JSON object. Do not include markdown formatting or extra text."
)


def build_quiz_prompt(
    content: str, question_count: int, difficulty: str, style_instruction: str
) -> str:
    """Build the full user prompt for quiz generation."""
    return (
        f"{TASK_INSTRUCTION}\n\n"
        f"{style_instruction}\n\n"
        f"Number of questions to generate: {question_count}\n"
        f"Difficulty level: {difficulty}\n\n"
        f"{OUTPUT_SCHEMA}\n\n"
        f"Student notes:\n{content}"
    )
