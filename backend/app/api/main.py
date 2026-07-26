"""
DRISHTI FastAPI Application Factory
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import auth, cases, copilot, feed, firs, graph, hypotheses
from app.core.config import get_settings

settings = get_settings()


def create_app() -> FastAPI:
    app = FastAPI(
        title="DRISHTI — Investigative Intelligence Operating System",
        description="Karnataka State Police AI-First Investigative Intelligence Platform",
        version="0.1.0",
        debug=settings.app_debug,
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Mount API routers
    app.include_router(auth.router, prefix="/api/v1")
    app.include_router(firs.router, prefix="/api/v1")
    app.include_router(cases.router, prefix="/api/v1")
    app.include_router(hypotheses.router, prefix="/api/v1")
    app.include_router(feed.router, prefix="/api/v1")
    app.include_router(graph.router, prefix="/api/v1")
    app.include_router(copilot.router, prefix="/api/v1")

    @app.get("/health", tags=["Health"])
    async def health_check():
        return {"status": "ok", "system": "DRISHTI", "version": "0.1.0"}

    return app


app = create_app()
