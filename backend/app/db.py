"""Database engine. One engine per process; connections are checked before use because
Neon scales compute to zero and drops idle connections."""

from functools import lru_cache

from sqlalchemy import Engine, create_engine, text

from app.config import get_settings


@lru_cache
def get_engine() -> Engine:
    settings = get_settings()
    if not settings.database_url:
        raise RuntimeError("DATABASE_URL is not set")
    return create_engine(
        settings.sqlalchemy_url,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=5,
        pool_recycle=300,
    )


def ping_database() -> str:
    """Run a trivial query and return the server version string."""
    with get_engine().connect() as conn:
        return conn.execute(text("select version()")).scalar_one()
