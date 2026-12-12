"""T-I0-09: the migrate job entry point fails safely and never logs the connection string."""

from __future__ import annotations

import os

import pytest

from fragrance_app import migrate

UNREACHABLE_URL = (
    "postgresql://app_migrate:pw-should-not-leak@127.0.0.1:1/fragrance?sslmode=disable"
)


def test_missing_url_returns_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("APP_DATABASE_URL", raising=False)
    assert migrate.main() == 2
    assert "migrate_missing_database_url" in capsys.readouterr().out


def test_unreachable_database_fails_without_leaking_url(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("APP_DATABASE_URL", UNREACHABLE_URL)
    monkeypatch.setattr(migrate, "CONNECT_TIMEOUT_SECONDS", 2)
    assert migrate.main() == 1
    out = capsys.readouterr().out
    assert "migrate_connection_failed" in out
    assert "pw-should-not-leak" not in out
    assert "127.0.0.1" not in out


@pytest.mark.skipif(not os.environ.get("TEST_DATABASE_URL"), reason="needs TEST_DATABASE_URL")
def test_reachable_database_succeeds(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_DATABASE_URL", os.environ["TEST_DATABASE_URL"])
    assert migrate.main() == 0
