"""Runtime configuration read from environment variables (no secrets in the repository)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

DEFAULT_MAX_BODY_BYTES = 64 * 1024


@dataclass(frozen=True, slots=True)
class Settings:
    """Application settings.

    - ``static_dir``: directory with the built PWA; when unset only the API is served.
    - ``max_body_bytes``: maximum accepted request body size (FND-SEC-06).
    - ``log_level``: root log level.
    """

    static_dir: Path | None = None
    max_body_bytes: int = DEFAULT_MAX_BODY_BYTES
    log_level: str = "INFO"

    @classmethod
    def from_env(cls) -> Settings:
        static = os.environ.get("APP_STATIC_DIR")
        max_body = int(os.environ.get("APP_MAX_BODY_BYTES", str(DEFAULT_MAX_BODY_BYTES)))
        if max_body <= 0:
            raise ValueError("APP_MAX_BODY_BYTES must be positive")
        return cls(
            static_dir=Path(static) if static else None,
            max_body_bytes=max_body,
            log_level=os.environ.get("APP_LOG_LEVEL", "INFO").upper(),
        )
