"""Static file serving for the built PWA with explicit cache rules."""

from __future__ import annotations

from starlette.responses import Response
from starlette.staticfiles import StaticFiles
from starlette.types import Scope

IMMUTABLE = "public, max-age=31536000, immutable"
REVALIDATE = "no-cache"


class PwaStaticFiles(StaticFiles):
    """Hashed build assets are immutable; everything else (index.html, sw.js,
    manifest) must be revalidated so a new deploy is picked up."""

    async def get_response(self, path: str, scope: Scope) -> Response:
        response = await super().get_response(path, scope)
        if response.status_code == 200:
            response.headers["Cache-Control"] = (
                IMMUTABLE if path.startswith("assets/") else REVALIDATE
            )
        return response
