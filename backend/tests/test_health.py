"""T-I0-02 · FND-OPS-03 · AC-OPS-03."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_healthz_ok_without_session(client: TestClient) -> None:
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_healthz_reveals_no_versions(client: TestClient) -> None:
    response = client.get("/healthz")
    lowered = {k.lower() for k in response.headers}
    assert "server" not in lowered
    assert "x-powered-by" not in lowered
    assert set(response.json()) == {"status"}
    assert response.headers["cache-control"] == "no-store"


def test_interactive_docs_and_openapi_are_not_served(client: TestClient) -> None:
    for path in ("/docs", "/redoc", "/openapi.json"):
        assert client.get(path).status_code == 404
