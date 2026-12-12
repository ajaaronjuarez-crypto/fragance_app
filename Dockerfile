# syntax=docker/dockerfile:1
# T-I0-04 · FND-OPS-01, FND-APP-07: one image serves the API and the PWA (ADR-0002).
# Base images are pinned by digest (update them deliberately, via PR).

ARG NODE_IMAGE=node:22-alpine@sha256:2dcba0c1231f6aeb65339ab6c76a46f4c1e5f697de5a48243abdcbf50edbc498
ARG PYTHON_IMAGE=python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7

# ---- 1. Frontend build -------------------------------------------------------
FROM ${NODE_IMAGE} AS frontend
WORKDIR /build
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY frontend/ ./
# Short commit SHA shown in the app (FND-APP-07). Not exposed by /healthz (FND-OPS-03).
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}
RUN npm run build

# ---- 2. Python dependencies --------------------------------------------------
FROM ${PYTHON_IMAGE} AS backend-deps
ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never
RUN pip install --no-cache-dir uv==0.11.32
WORKDIR /app
COPY backend/pyproject.toml backend/uv.lock backend/README.md ./
RUN uv sync --frozen --no-dev --no-install-project
COPY backend/src ./src
RUN uv sync --frozen --no-dev

# ---- 3. Runtime --------------------------------------------------------------
FROM ${PYTHON_IMAGE} AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/app/.venv/bin:${PATH}" \
    APP_STATIC_DIR=/app/static \
    PORT=8080 \
    SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid app --no-create-home --shell /usr/sbin/nologin app
WORKDIR /app
COPY --from=backend-deps --chown=root:root /app /app
COPY --from=frontend --chown=root:root /build/dist /app/static
# psycopg's bundled libpq/OpenSSL ignores the Debian trust store unless SSL_CERT_FILE is
# set; without it, sslmode=verify-full&sslrootcert=system fails (TM-21, verified locally).
USER 10001:10001
EXPOSE 8080
# --no-access-log: uvicorn's access log includes the client IP (FND-PRV-02); the app
# writes its own allowlisted request log instead. --no-server-header: no versions.
CMD ["sh", "-c", "exec uvicorn fragrance_app.main:app --host 0.0.0.0 --port \"${PORT}\" --no-access-log --no-server-header"]
