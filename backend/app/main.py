"""Twiggy backend: one FastAPI service that will hold the Commerce API, the MCP server (/mcp)
and the Genie agent. Day 1 ships only health endpoints so the deploy pipeline is proven early."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.db import ping_database

settings = get_settings()

app = FastAPI(title="Twiggy", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    """Liveness check. Never touches the database, so the keep-warm ping
    does not keep Neon's compute awake (which would burn free-tier hours)."""
    return {"status": "ok", "service": "twiggy", "environment": settings.environment}


@app.get("/api/health/db")
def health_db():
    """Readiness check that runs `select version()` on Postgres. For manual checks only."""
    try:
        version = ping_database()
    except Exception as exc:  # report, don't crash: this endpoint exists to diagnose
        return JSONResponse(
            status_code=503,
            content={"status": "error", "database": "unreachable", "detail": type(exc).__name__},
        )
    return {"status": "ok", "database": "reachable", "version": version.split(" on ")[0]}
