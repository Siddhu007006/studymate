"""FastAPI application entry point.

Configures:
    - Application metadata (title, version)
    - CORS (configurable via environment)
    - Request ID middleware
    - Request logging middleware
    - Centralized exception handlers
    - API router under /api/v1
    - Startup validation (Gemini API key)
"""

import time
import uuid
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from app.api.router import api_router
from app.core.config import get_settings
from app.core.exceptions import AppError
from app.core.logging import get_logger, setup_logging

setup_logging()
logger = get_logger("app.main")

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not settings.gemini_api_key:
        logger.warning(
            "GEMINI_API_KEY is not set. AI endpoints will return 503 until configured."
        )
    yield


def create_app() -> FastAPI:
    """Application factory."""
    app = FastAPI(
        title=settings.app_title,
        version=settings.app_version,
        description="AI-powered student utility backend for summarization, quizzes, explanations, and answer improvement.",
        docs_url="/docs",
        redoc_url="/redoc",
        lifespan=lifespan,
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        allow_headers=["*"],
    )

    # Request ID + logging middleware
    @app.middleware("http")
    async def request_middleware(request: Request, call_next):
        request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        request.state.request_id = request_id

        start_time = time.time()
        method = request.method
        path = request.url.path

        logger.info(
            "Request started | request_id=%s method=%s path=%s",
            request_id,
            method,
            path,
        )

        try:
            response = await call_next(request)
        except Exception:
            logger.error(
                "Request failed | request_id=%s method=%s path=%s",
                request_id,
                method,
                path,
            )
            return JSONResponse(
                status_code=500,
                content={
                    "error": {
                        "code": "INTERNAL_ERROR",
                        "message": "An unexpected error occurred.",
                    }
                },
                headers={"X-Request-ID": request_id},
            )

        process_time = (time.time() - start_time) * 1000
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time"] = f"{process_time:.2f}ms"

        logger.info(
            "Request completed | request_id=%s method=%s path=%s status=%d duration=%.2fms",
            request_id,
            method,
            path,
            response.status_code,
            process_time,
        )

        return response

    # Exception handlers
    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError):
        logger.error(
            "Application error | request_id=%s code=%s status=%d",
            getattr(request.state, "request_id", "unknown"),
            exc.error_code,
            exc.status_code,
        )
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "code": exc.error_code,
                    "message": exc.message,
                    **({"details": exc.details} if exc.details else {}),
                }
            },
            headers={"X-Request-ID": getattr(request.state, "request_id", "")},
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError):
        logger.warning(
            "Validation error | request_id=%s errors=%s",
            getattr(request.state, "request_id", "unknown"),
            str(exc.errors())[:500],
        )
        return JSONResponse(
            status_code=422,
            content={
                "error": {
                    "code": "INVALID_INPUT",
                    "message": "The provided input is invalid.",
                    "details": jsonable_encoder(exc.errors()),
                }
            },
            headers={"X-Request-ID": getattr(request.state, "request_id", "")},
        )

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request: Request, exc: Exception):
        logger.error(
            "Unhandled error | request_id=%s type=%s",
            getattr(request.state, "request_id", "unknown"),
            type(exc).__name__,
        )
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "code": "INTERNAL_ERROR",
                    "message": "An unexpected error occurred.",
                }
            },
            headers={"X-Request-ID": getattr(request.state, "request_id", "")},
        )

    # Routers
    app.include_router(api_router)

    return app


app = create_app()
