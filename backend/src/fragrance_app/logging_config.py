"""JSON logging with an allowlist of fields (FND-PRV-02).

Only the fields in ``ALLOWED_FIELDS`` are ever written. Bodies, cookies, headers, IP
addresses and exception messages are never logged, so personal data cannot leak
through a log line by accident.
"""

from __future__ import annotations

import json
import logging
import sys
from datetime import UTC, datetime
from typing import Any

ALLOWED_FIELDS: frozenset[str] = frozenset(
    {
        "request_id",
        "method",
        "path",
        "status",
        "duration_ms",
        "exc_type",
        "stack",
    }
)

LOGGER_NAME = "fragrance_app"


class AllowlistJsonFormatter(logging.Formatter):
    """Formats records as one JSON object per line, keeping only allowlisted extras."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "time": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "severity": record.levelname,
            "message": record.msg if isinstance(record.msg, str) else "event",
        }
        for key in ALLOWED_FIELDS:
            if key in record.__dict__:
                payload[key] = record.__dict__[key]
        return json.dumps(payload, ensure_ascii=False, default=str)


class _StdoutHandler(logging.StreamHandler):  # type: ignore[type-arg]
    """Writes to the *current* ``sys.stdout`` (Cloud Run collects stdout)."""

    _fragrance_app = True

    @property
    def stream(self) -> Any:
        return sys.stdout

    @stream.setter
    def stream(self, _: Any) -> None:
        pass


def configure_logging(level: str = "INFO") -> logging.Logger:
    """Configure the application logger to write allowlisted JSON to stdout."""
    logger = logging.getLogger(LOGGER_NAME)
    logger.setLevel(level)
    logger.propagate = False
    if not any(getattr(h, "_fragrance_app", False) for h in logger.handlers):
        handler = _StdoutHandler()
        handler.setFormatter(AllowlistJsonFormatter())
        logger.addHandler(handler)
    return logger


def get_logger() -> logging.Logger:
    return logging.getLogger(LOGGER_NAME)
