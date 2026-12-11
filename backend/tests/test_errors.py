"""T-I0-02 · FND-SEC-09 · AC-SEC-09; FND-SEC-06 (body limit, validation shape)."""

from __future__ import annotations

from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

from fragrance_app.config import Settings
from fragrance_app.main import create_app

INTERNAL_DETAIL = "SELECT * FROM secret_table WHERE id=42"


class Payload(BaseModel):
    name: str = Field(max_length=10)


@pytest.fixture
def api_app() -> FastAPI:
    """API-only app (no PWA mount) with extra routes to force errors."""
    app = create_app(Settings(max_body_bytes=1024))
    _add_test_routes(app)
    return app


def _add_test_routes(app: FastAPI) -> None:
    @app.get("/boom")
    async def boom() -> None:
        raise RuntimeError(INTERNAL_DETAIL)

    @app.post("/echo")
    async def echo(payload: Payload) -> Payload:
        return payload


def test_forced_error_returns_generic_message(api_app: FastAPI) -> None:
    with TestClient(api_app, raise_server_exceptions=False) as client:
        response = client.get("/boom")
    assert response.status_code == 500
    assert response.json() == {"error": "internal_error"}
    assert "secret_table" not in response.text
    assert "Traceback" not in response.text
    assert "content-security-policy" in response.headers


def test_unknown_api_route_is_json_not_found(client: TestClient) -> None:
    response = client.get("/api/v1/does-not-exist")
    assert response.status_code == 404
    assert response.json() == {"error": "not_found"}


def test_validation_error_does_not_echo_input(api_app: FastAPI) -> None:
    with TestClient(api_app) as client:
        response = client.post("/echo", json={"name": "x" * 50})
    assert response.status_code == 422
    assert response.json() == {"error": "validation_error"}


def test_body_over_limit_is_rejected_by_content_length(api_app: FastAPI) -> None:
    with TestClient(api_app) as client:
        response = client.post("/echo", content=b"x" * 2048)
    assert response.status_code == 413
    assert response.json() == {"error": "validation_error"}


def test_streamed_body_over_limit_is_rejected(api_app: FastAPI) -> None:

    def chunks() -> Iterator[bytes]:
        for _ in range(4):
            yield b"x" * 512

    with TestClient(api_app) as client:
        response = client.post("/echo", content=chunks())
    assert response.status_code == 413
    assert response.json() == {"error": "validation_error"}
