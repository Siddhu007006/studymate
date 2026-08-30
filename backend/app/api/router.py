"""API router aggregating all route modules under /api/v1."""

from fastapi import APIRouter

from app.api.routes import explain, health, improve, quiz, summarize

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
api_router.include_router(summarize.router)
api_router.include_router(quiz.router)
api_router.include_router(explain.router)
api_router.include_router(improve.router)
