# StudyMate AI — Backend

## Project Overview

StudyMate AI is an AI-powered student utility application. This backend provides four core AI capabilities through clean REST APIs:

1. **Note Summarization** — Transform student notes into structured summaries with key points, important terms, and revision tips.
2. **Quiz Generation** — Generate multiple-choice quizzes with four options, correct answers, and explanations.
3. **Concept Explanation** — Explain concepts at beginner, intermediate, or advanced levels with analogies and examples.
4. **Answer Improvement** — Improve student answers while preserving original meaning, with feedback on strengths and corrections.

The backend is built with FastAPI and integrates with the Google Gemini API for AI generation.

---

## Features

- Four AI-powered educational endpoints
- Optional `response_style` field on all AI endpoints (quick_revision, detailed_learning, exam_preparation)
- Structured LLM output via Gemini's JSON schema support (no raw text parsing)
- Centralized AI service abstraction with retry and exponential backoff
- Comprehensive input validation with clear error messages
- Centralized exception handling with machine-readable error codes
- Structured logging with request correlation IDs
- Configurable CORS via environment variables
- Full pytest test suite with mocked Gemini calls
- Docker support for production deployment

---

## Architecture

```
Frontend (any HTTP client)
        ↓
    FastAPI (API layer)
        ↓
  Feature Services
  (summarize / quiz / explain / improve)
        ↓
     AI Service (AIService)
        ↓
    Google Gemini API
```

**Layer responsibilities:**

- **Routes** — Receive HTTP requests, delegate to feature services, return JSON responses.
- **Feature Services** — Build prompts, call the AI service, return typed Pydantic models.
- **AI Service** — Owns the Gemini client, structured output configuration, retry logic, timeout handling, and exception translation.
- **Prompts** — Separate modules for each feature containing system instructions, task instructions, and output schemas.

---

## Setup

### Prerequisites

- Python 3.12+
- A Google Gemini API key (get one at https://aistudio.google.com/apikey)

### Installation

```bash
# Clone the repository and navigate to the backend directory
cd backend

# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Linux/macOS:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Environment Configuration

Copy the example environment file and fill in your values:

```bash
cp .env.example .env
```

Edit `.env` and set your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.6-flash
ENVIRONMENT=development
LOG_LEVEL=INFO
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000,http://localhost:3001
REQUEST_TIMEOUT_SECONDS=0
MAX_RETRIES=3
```

**Required variables:**

| Variable | Description | Default |
|---|---|---|
| `GEMINI_API_KEY` | Your Google Gemini API key (required) | — |
| `GEMINI_MODEL` | The Gemini model to use | `gemini-3.6-flash` |
| `ENVIRONMENT` | `development` or `production` | `development` |
| `LOG_LEVEL` | Logging level (`DEBUG`, `INFO`, `WARNING`, `ERROR`) | `INFO` |
| `ALLOWED_ORIGINS` | Comma-separated list of allowed CORS origins | `http://localhost:5173,http://localhost:3000,http://localhost:3001` |
| `REQUEST_TIMEOUT_SECONDS` | Timeout for AI requests (0 = wait until complete) | `0` |
| `MAX_RETRIES` | Max retry attempts for transient AI failures | `3` |

### Run the Server

```bash
uvicorn app.main:app --reload
```

The server starts at `http://localhost:8000`.

Interactive API documentation is available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## Testing

Run the full test suite:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

All tests mock the Gemini API — no real API key is needed for testing.

---

## API Examples

### Health Check

```bash
curl http://localhost:8000/api/v1/health
```

### Response Style

All four AI endpoints accept an optional `response_style` field that controls how the AI presents its response. Allowed values:

| Value | Description |
|---|---|
| `quick_revision` | Concise, focused on key facts and definitions for fast recall |
| `detailed_learning` | More explanatory with step-by-step reasoning and examples (default) |
| `exam_preparation` | Exam-focused: definitions, important concepts, common mistakes, recall-friendly |

If omitted, `detailed_learning` is used. Existing requests without `response_style` continue to work unchanged.

### Summarize Notes

```bash
curl -X POST http://localhost:8000/api/v1/summarize \
  -H "Content-Type: application/json" \
  -d '{"content": "Photosynthesis is the process by which plants use sunlight to synthesize foods from carbon dioxide and water.", "response_style": "exam_preparation"}'
```

### Generate Quiz

```bash
curl -X POST http://localhost:8000/api/v1/quiz \
  -H "Content-Type: application/json" \
  -d '{"content": "Photosynthesis is the process by which plants use sunlight.", "question_count": 5, "difficulty": "medium", "response_style": "exam_preparation"}'
```

### Explain Concept

```bash
curl -X POST http://localhost:8000/api/v1/explain \
  -H "Content-Type: application/json" \
  -d '{"topic": "Binary Search Tree", "difficulty": "beginner", "response_style": "detailed_learning"}'
```

### Improve Answer

```bash
curl -X POST http://localhost:8000/api/v1/improve \
  -H "Content-Type: application/json" \
  -d '{"question": "What is photosynthesis?", "answer": "Photosynthesis is how plants make food from sunlight.", "response_style": "exam_preparation"}'
```

---

## Docker

Build and run the container:

```bash
docker build -t studymate-backend .
docker run -p 8000:8000 --env-file .env studymate-backend
```

The container starts Uvicorn with production settings. Pass environment variables via `--env-file` or `-e` flags.

---

## Error Handling

All errors return a consistent JSON format:

```json
{
  "error": {
    "code": "AI_SERVICE_UNAVAILABLE",
    "message": "The AI service is temporarily unavailable. Please try again."
  }
}
```

**Error codes:**

| Code | HTTP Status | Description |
|---|---|---|
| `INVALID_INPUT` | 422 | Request validation failed |
| `CONTENT_TOO_LARGE` | 400 | Input exceeds maximum length |
| `AI_SERVICE_UNAVAILABLE` | 503 | Gemini is unavailable |
| `AI_TIMEOUT` | 504 | Gemini did not respond in time |
| `AI_RATE_LIMITED` | 429 | Gemini rate limit reached |
| `INVALID_AI_RESPONSE` | 502 | Gemini returned malformed data |
| `AI_AUTH_ERROR` | 503 | Gemini authentication failed |
| `INTERNAL_ERROR` | 500 | Unexpected server error |

---

## Frontend Integration

The backend exposes all endpoints under the `/api/v1` prefix. To connect a frontend:

1. Set `ALLOWED_ORIGINS` in the backend `.env` to include your frontend URL (e.g., `http://localhost:5173`).
2. Make `POST` requests to the endpoints listed above with `Content-Type: application/json`.
3. All responses are JSON — no HTML or UI logic is embedded.
4. Every response includes an `X-Request-ID` header for tracing.
5. Handle the error response format above for all error states.

**Base URL:** `http://localhost:8000/api/v1`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/health` | Health check |
| POST | `/api/v1/summarize` | Summarize notes |
| POST | `/api/v1/quiz` | Generate quiz |
| POST | `/api/v1/explain` | Explain concept |
| POST | `/api/v1/improve` | Improve answer |

---

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI app factory, middleware, exception handlers
│   ├── api/
│   │   ├── router.py        # Aggregates all route modules
│   │   └── routes/
│   │       ├── health.py
│   │       ├── summarize.py
│   │       ├── quiz.py
│   │       ├── explain.py
│   │       └── improve.py
│   ├── core/
│   │   ├── config.py        # Environment-driven settings
│   │   ├── exceptions.py    # Custom exceptions with HTTP codes
│   │   └── logging.py       # Structured logging setup
│   ├── models/
│   │   ├── requests.py      # Pydantic request models with validation
│   │   └── responses.py     # Pydantic response models
│   ├── prompts/
│   │   ├── response_style.py  # Centralized response-style instructions
│   │   ├── summarize.py     # System instruction + prompt builder
│   │   ├── quiz.py
│   │   ├── explain.py
│   │   └── improve.py
│   ├── services/
│   │   ├── ai_service.py     # Gemini client, retry, structured output
│   │   ├── summarize_service.py
│   │   ├── quiz_service.py
│   │   ├── explain_service.py
│   │   └── improve_service.py
│   └── utils/
│       └── validation.py    # Input validation helpers
├── tests/
│   ├── conftest.py           # Shared fixtures (test client, mock AI)
│   ├── test_health.py
│   ├── test_validation.py
│   ├── test_summarize.py
│   ├── test_quiz.py
│   ├── test_explain.py
│   ├── test_improve.py
│   └── test_response_style.py
├── .env.example
├── .gitignore
├── requirements.txt
├── pytest.ini
├── README.md
└── Dockerfile
```
