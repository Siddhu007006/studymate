# StudyMate AI

An AI-powered study companion that turns class notes, questions, and draft answers into focused learning material — summaries, practice quizzes, concept explanations, and improved answers — powered by Google Gemini.

## Features

- **Summarize Notes** — condenses long notes into a summary, key points, important terms (with definitions), and revision tips.
- **Generate Quiz** — creates multiple-choice quizzes (1–20 questions, easy/medium/hard) from your notes, each with four options, the correct answer, and an explanation.
- **Explain Concept** — explains any topic at beginner/intermediate/advanced level with an analogy, a concrete example, key takeaways, and common mistakes.
- **Improve Answer** — rewrites a draft answer to an exam question and lists its strengths, improvements, and technical corrections.
- **Response styles** — every utility supports three output styles: Quick Revision, Detailed Learning, and Exam Preparation.
- **Dark/light theme**, copy-to-clipboard results, and responsive design.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js 15 (App Router), React 19, TypeScript, Tailwind CSS, shadcn/ui |
| Backend | Python 3.12, FastAPI, Uvicorn, Pydantic v2 |
| AI | Google Gemini (`gemini-3.6-flash` via the `google-genai` SDK) with structured JSON output, retries, and exponential backoff |
| Tests | pytest + pytest-asyncio (58 tests) |

## Project Structure

```
studymate/
├── backend/
│   ├── app/
│   │   ├── main.py               # FastAPI app: CORS, request logging, error handlers
│   │   ├── api/                  # Routes under /api/v1 (health, summarize, quiz, explain, improve)
│   │   ├── core/                 # Settings, logging, app exceptions
│   │   ├── models/               # Pydantic request/response schemas
│   │   ├── prompts/              # Per-utility prompt templates + response styles
│   │   └── services/             # Feature services + Gemini AIService wrapper
│   ├── tests/                    # 58 pytest tests
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── app/                      # Pages: /, /study, /about
    ├── components/               # Workspace UI, response-style selector, shadcn/ui
    ├── hooks/use-study-mate.ts   # State management for the study workspace
    └── lib/
        ├── services/api.ts       # API client (NEXT_PUBLIC_API_BASE_URL, defaults to :8000)
        └── types/api.ts          # Request/response types mirroring the backend schemas
```

## Getting Started

### Prerequisites

- Python 3.12+
- Node.js 18+ (v25 used in development) and npm
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### 1. Backend

```bash
cd backend
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt   # Windows
source .venv/bin/activate && pip install -r requirements.txt  # macOS/Linux

# Configure environment
cp .env.example .env    # then set GEMINI_API_KEY=your-key
```

Start the server (port 8000):

```bash
.venv/Scripts/python -m uvicorn app.main:app --reload --port 8000
```

Interactive API docs: http://localhost:8000/docs

### 2. Frontend

```bash
cd frontend
npm install
npm run dev            # http://localhost:3000
```

The frontend calls the backend at `NEXT_PUBLIC_API_BASE_URL` (defaults to `http://localhost:8000/api/v1`). CORS on the backend already allows `http://localhost:3000`.

## API Reference

All endpoints are under `/api/v1`. `response_style` is one of `quick_revision`, `detailed_learning` (default), or `exam_preparation`.

| Endpoint | Method | Request body | Response fields |
|---|---|---|---|
| `/health` | GET | — | `status`, `service` |
| `/summarize` | POST | `content`, `response_style` | `summary`, `key_points[]`, `important_terms[{term, definition}]`, `revision_tips[]` |
| `/quiz` | POST | `content`, `question_count` (1–20), `difficulty` (easy/medium/hard), `response_style` | `questions[{question, options[4], correct_answer, explanation}]` |
| `/explain` | POST | `topic`, `difficulty` (beginner/intermediate/advanced), `response_style` | `topic`, `explanation`, `analogy`, `example`, `key_takeaways[]`, `common_mistakes[]` |
| `/improve` | POST | `question`, `answer`, `response_style` | `improved_answer`, `strengths[]`, `improvements[]`, `technical_corrections[]` |

Errors return `{ "error": { "code", "message", "details? } }` with an appropriate HTTP status (400/422 validation, 503 AI service, 500 internal). Every response carries `X-Request-ID` and `X-Process-Time` headers.

Example:

```bash
curl -X POST http://localhost:8000/api/v1/summarize \
  -H "Content-Type: application/json" \
  -d '{"content": "Paste your notes here...", "response_style": "detailed_learning"}'
```

## Configuration

Backend settings live in `backend/.env` (see `.env.example`):

| Variable | Default | Description |
|---|---|---|
| `GEMINI_API_KEY` | — | **Required** for AI endpoints (they return 503 without it) |
| `GEMINI_MODEL` | `gemini-3.6-flash` | The Gemini model used for answer generation |
| `ALLOWED_ORIGINS` | `http://localhost:5173,http://localhost:3000,http://localhost:3001` | Comma-separated CORS origins |
| `REQUEST_TIMEOUT_SECONDS` | `0` | Per-attempt Gemini timeout (0 = wait until complete) |
| `MAX_RETRIES` | `3` | Retry attempts with exponential backoff for transient AI failures |

Input limits: content ≤ 200,000 chars, topic ≤ 500, question ≤ 2,000, answer ≤ 10,000.

## Testing

```bash
# Backend (58 tests)
cd backend && .venv/Scripts/python -m pytest

# Frontend production build
cd frontend && npm run build
```

## Notes

- The application has no authentication; the study workspace is open to all visitors.
- Large inputs (10k–100k+ chars) are processed smoothly without premature timeouts.

## License

All rights reserved.
