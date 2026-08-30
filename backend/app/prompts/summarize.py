"""Prompt construction for the note summarization feature."""

SYSTEM_INSTRUCTION = (
    "You are an expert academic tutor specializing in helping students study effectively. "
    "Your task is to summarize student-provided notes into a structured, exam-useful format. "
    "Do not introduce facts that are not supported by the notes. "
    "Prioritize accuracy, clarity, exam usefulness, and concise explanations. "
    "If the notes contain insufficient information to produce a meaningful summary, "
    "return a summary stating that the notes were too sparse, with empty lists for the other fields."
)

TASK_INSTRUCTION = (
    "Read the student's notes below and produce a structured summary.\n\n"
    "Requirements:\n"
    "- The summary should be 2-4 sentences capturing the core idea.\n"
    "- Extract 3-8 key points as concise statements.\n"
    "- Identify 2-6 important terms with clear definitions.\n"
    "- Provide 2-5 practical revision tips.\n"
    "- Do not hallucinate information not present in the notes.\n"
    "- Use clear, student-friendly language."
)

OUTPUT_SCHEMA = (
    "Return your response as a JSON object with exactly this structure:\n"
    "{\n"
    '  "summary": "A concise summary of the notes.",\n'
    '  "key_points": ["Key point 1", "Key point 2"],\n'
    '  "important_terms": [\n'
    '    {"term": "Term name", "definition": "A concise definition."}\n'
    "  ],\n"
    '  "revision_tips": ["Tip 1", "Tip 2"]\n'
    "}\n"
    "Return only the JSON object. Do not include markdown formatting or extra text."
)


def build_summarize_prompt(content: str, style_instruction: str) -> str:
    """Build the full user prompt for summarization."""
    return (
        f"{TASK_INSTRUCTION}\n\n"
        f"{style_instruction}\n\n"
        f"{OUTPUT_SCHEMA}\n\n"
        f"Student notes:\n{content}"
    )
