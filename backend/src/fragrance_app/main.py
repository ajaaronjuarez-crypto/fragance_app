"""FastAPI application factory (T-I0-02).

Serves ``/healthz``, the ``/api/v1`` router and, when configured, the built PWA from the
same origin (plan.md §2).
"""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict
from starlette.exceptions import HTTPException as StarletteHTTPException

from fragrance_app.config import Settings
from fragrance_app.logging_config import configure_logging
from fragrance_app.middleware import (
    BodySizeLimitMiddleware,
    ErrorShieldMiddleware,
    RequestLoggingMiddleware,
    SecurityHeadersMiddleware,
)
from fragrance_app.static import PwaStaticFiles

ErrorCode = Literal[
    "unauthorized",
    "not_found",
    "validation_error",
    "ceremony_failed",
    "reauth_required",
    "too_many_requests",
    "internal_error",
]

_STATUS_TO_ERROR: dict[int, ErrorCode] = {
    400: "validation_error",
    401: "unauthorized",
    404: "not_found",
    405: "not_found",
    413: "validation_error",
    422: "validation_error",
    429: "too_many_requests",
}


class HealthResponse(BaseModel):
    """Health check body: no data, no component versions (FND-OPS-03)."""

    model_config = ConfigDict(extra="forbid")
    status: Literal["ok"] = "ok"


def error_code_for(status: int) -> ErrorCode:
    if status in _STATUS_TO_ERROR:
        return _STATUS_TO_ERROR[status]
    return "internal_error" if status >= 500 else "validation_error"


async def _http_exception_handler(_: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, StarletteHTTPException):  # pragma: no cover - registration guard
        raise exc
    return JSONResponse(
        {"error": error_code_for(exc.status_code)},
        status_code=exc.status_code,
        headers=exc.headers,
    )


async def _validation_exception_handler(_: Request, __: Exception) -> JSONResponse:
    # Never echo the rejected input back to the client.
    return JSONResponse({"error": "validation_error"}, status_code=422)


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings.from_env()
    configure_logging(settings.log_level)

    # Interactive docs load scripts from a CDN and would break the CSP; the OpenAPI
    # document is still generated in-process for the contract drift test (T-I0-17).
    app = FastAPI(
        title="Personal Fragrance Advisor API",
        version="0.1.0",
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
    )
    app.add_exception_handler(StarletteHTTPException, _http_exception_handler)
    app.add_exception_handler(RequestValidationError, _validation_exception_handler)

    @app.get("/healthz", response_model=HealthResponse, tags=["meta"])
    async def healthz() -> HealthResponse:
        return HealthResponse()

    api = APIRouter(prefix="/api/v1")
    # Auth and meta endpoints are added in later tasks (T-I0-12..16).
    app.include_router(api)

    if settings.static_dir is not None:
        app.mount("/", PwaStaticFiles(directory=settings.static_dir, html=True), name="pwa")

    # Last added runs first: logging -> headers -> error shield -> body limit -> app.
    app.add_middleware(BodySizeLimitMiddleware, max_bytes=settings.max_body_bytes)
    app.add_middleware(ErrorShieldMiddleware)
    app.add_middleware(SecurityHeadersMiddleware)
    app.add_middleware(RequestLoggingMiddleware)
    return app


app = create_app()
