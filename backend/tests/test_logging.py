"""T-I0-02 · FND-PRV-02: logs are allowlisted JSON with no personal data."""

from __future__ import annotations

import json

import pytest
from fastapi.testclient import TestClient


def test_request_log_contains_only_allowlisted_fields(
    client: TestClient, capsys: pytest.CaptureFixture[str]
) -> None:
    capsys.readouterr()
    client.post(
        "/api/v1/missing?email=person@example.com",
        content=b'{"name":"Private Person"}',
        headers={
            "Authorization": "Bearer top-secret-token",
            "Cookie": "__Host-session=session-secret",
            "X-Forwarded-For": "203.0.113.7",
            "User-Agent": "UniqueAgent/1.0",
        },
    )
    out = capsys.readouterr().out.strip().splitlines()
    assert out, "expected one JSON log line"
    record = json.loads(out[-1])
    assert set(record) <= {
        "time",
        "severity",
        "message",
        "request_id",
        "method",
        "path",
        "status",
        "duration_ms",
    }
    assert record["path"] == "/api/v1/missing"
    for forbidden in (
        "person@example.com",
        "Private Person",
        "top-secret-token",
        "session-secret",
        "203.0.113.7",
        "UniqueAgent",
    ):
        assert forbidden not in out[-1]
