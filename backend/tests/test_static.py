"""T-I0-02/03: the PWA is served from the same origin with explicit cache rules."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_index_is_served_and_revalidated(client: TestClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "<title>t</title>" in response.text
    assert response.headers["cache-control"] == "no-cache"


def test_service_worker_is_revalidated(client: TestClient) -> None:
    assert client.get("/sw.js").headers["cache-control"] == "no-cache"


def test_hashed_assets_are_immutable(client: TestClient) -> None:
    response = client.get("/assets/index-abc123.js")
    assert response.status_code == 200
    assert "immutable" in response.headers["cache-control"]
