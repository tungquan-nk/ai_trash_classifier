"""FastAPI application entry point."""

import logging
from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.routes.auth import router as auth_router
from app.api.routes.history import router as history_router
from app.api.routes.predictions import router
from app.core import database as db_module
from app.core.config import CORS_ALLOW_ORIGINS, MAX_REQUEST_BYTES
from app.core.database import get_db, init_db
from app.core.middleware import RequestSizeLimitMiddleware
from app.schemas.prediction import ErrorResponse
from app.services.classifier import classifier_service


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Load the classifier and initialize the database before serving requests."""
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
    description="Image upload and trash classification API powered by the configured ResNet18 model.",
    lifespan=lifespan,
)
api.include_router(router)
api.include_router(auth_router)
api.include_router(history_router)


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
    logging.getLogger(__name__).error(
        "Unhandled backend error",
        exc_info=(type(exc), exc, exc.__traceback__),
    )
    response = ErrorResponse(detail="Internal server error.")
    return JSONResponse(status_code=500, content=response.model_dump())


# This pure ASGI middleware runs before routing and multipart form parsing while
# keeping the exported ``app`` as a regular FastAPI instance.
api.add_middleware(RequestSizeLimitMiddleware, max_bytes=MAX_REQUEST_BYTES)
if CORS_ALLOW_ORIGINS:
    api.add_middleware(
        CORSMiddleware,
        allow_origins=CORS_ALLOW_ORIGINS,
        allow_credentials="*" not in CORS_ALLOW_ORIGINS,
        allow_methods=["*"],
        allow_headers=["*"],
    )
app = api
