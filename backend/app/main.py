"""FastAPI application entry point."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
import logging
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.api.routes.auth import router as auth_router
from app.api.routes.history import router as history_router
from app.api.routes.predictions import router
from app.core import database as db_module
from app.core.config import (
    CORS_ALLOW_ORIGINS,
    DEFAULT_JWT_SECRET_KEY,
    FRONTEND_DIST_DIR,
    JWT_SECRET_KEY,
    MAX_REQUEST_BYTES,
)
from app.core.database import get_db, init_db
from app.core.middleware import RequestSizeLimitMiddleware
from app.schemas.prediction import ErrorResponse
from app.services.classifier import classifier_service

logger = logging.getLogger(__name__)

_SECURITY_HEADERS: tuple[tuple[bytes, bytes], ...] = (
    (b"x-content-type-options", b"nosniff"),
    (b"x-frame-options", b"DENY"),
    (b"referrer-policy", b"strict-origin-when-cross-origin"),
    (b"permissions-policy", b"camera=(self), microphone=(), geolocation=()"),
)
_RESERVED_API_PATHS = frozenset({"health", "docs", "redoc", "openapi.json"})


class SecurityHeadersMiddleware:
    """Attach baseline HTTP security headers without altering streaming/multipart bodies."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def send_with_headers(message: Message) -> None:
            if message["type"] == "http.response.start":
                headers = list(message.get("headers", []))
                existing = {name.lower() for name, _value in headers}
                for name, value in _SECURITY_HEADERS:
                    if name not in existing:
                        headers.append((name, value))
                message = {**message, "headers": headers}
            await send(message)

        await self.app(scope, receive, send_with_headers)


def mount_frontend_static(target_app: FastAPI, dist_dir: Path) -> bool:
    """Serve built frontend SPA assets from dist_dir when index.html is present."""
    resolved_dist = dist_dir.resolve()
    index_file = resolved_dist / "index.html"
    if not resolved_dist.is_dir() or not index_file.is_file():
        return False

    assets_dir = resolved_dist / "assets"
    if assets_dir.is_dir():
        target_app.mount(
            "/assets",
            StaticFiles(directory=str(assets_dir)),
            name="frontend-assets",
        )

    @target_app.get("/{full_path:path}", include_in_schema=False)
    def serve_frontend_spa(full_path: str) -> FileResponse:
        normalized = full_path.lstrip("/")
        if (
            normalized == "api"
            or normalized.startswith("api/")
            or normalized in _RESERVED_API_PATHS
        ):
            raise HTTPException(status_code=404, detail="Not Found")

        if normalized:
            candidate = (resolved_dist / normalized).resolve()
            if candidate.is_relative_to(resolved_dist) and candidate.is_file():
                return FileResponse(candidate)

        return FileResponse(index_file)

    return True


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Load the classifier and initialize the database before serving requests."""
    if JWT_SECRET_KEY == DEFAULT_JWT_SECRET_KEY or len(JWT_SECRET_KEY) < 32:
        logger.warning(
            "JWT_SECRET_KEY is using a development default or is shorter than 32 characters; "
            "configure a strong JWT_SECRET_KEY environment variable before production deployment."
        )

    initialized_default_db = False
    try:
        classifier_service.load()
        if get_db not in _app.dependency_overrides:
            init_db()
            initialized_default_db = True
        yield
    finally:
        if initialized_default_db:
            db_module.engine.dispose()
        classifier_service.cleanup()


api = FastAPI(
    title="AI Trash Classifier Backend",
    version="0.1.0",
    description="Image upload and trash classification API powered by the configured ResNet50 model.",
    lifespan=lifespan,
)
api.include_router(router)
api.include_router(auth_router)
api.include_router(history_router)
mount_frontend_static(api, FRONTEND_DIST_DIR)


@api.exception_handler(StarletteHTTPException)
async def http_error_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    """Keep HTTP errors in the documented, non-sensitive response shape."""
    detail = exc.detail if isinstance(exc.detail, str) else "Request could not be processed."
    response = ErrorResponse(detail=detail)
    return JSONResponse(
        status_code=exc.status_code,
        content=response.model_dump(),
        headers=exc.headers,
    )


@api.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Do not reflect parser internals or user-supplied values to clients."""
    response = ErrorResponse(detail="Request is missing required fields or is malformed.")
    return JSONResponse(status_code=422, content=response.model_dump())


@api.exception_handler(Exception)
async def unexpected_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Log unexpected failures server-side and return a generic client error."""
    logger.error(
        "Unhandled backend error",
        exc_info=(type(exc), exc, exc.__traceback__),
    )
    response = ErrorResponse(detail="Internal server error.")
    return JSONResponse(status_code=500, content=response.model_dump())


# Pure ASGI middlewares wrap the app cleanly while keeping the exported ``app``
# as a regular FastAPI instance.
api.add_middleware(RequestSizeLimitMiddleware, max_bytes=MAX_REQUEST_BYTES)
api.add_middleware(SecurityHeadersMiddleware)
if CORS_ALLOW_ORIGINS:
    api.add_middleware(
        CORSMiddleware,
        allow_origins=CORS_ALLOW_ORIGINS,
        allow_credentials="*" not in CORS_ALLOW_ORIGINS,
        allow_methods=["*"],
        allow_headers=["*"],
    )
app = api
