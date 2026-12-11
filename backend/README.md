# Backend

FastAPI app that serves the API (`/api/v1/*`), `/healthz` and the built PWA from the same origin (plan.md §2).

```bash
uv sync                      # install runtime + dev dependencies from uv.lock
uv run pytest                # tests
uv run ruff check . && uv run ruff format --check .
uv run mypy
uv run uvicorn fragrance_app.main:app --reload   # http://127.0.0.1:8000/healthz
```

Configuration is read from environment variables prefixed with `APP_` (see `src/fragrance_app/config.py`). No secret lives in this repository.
