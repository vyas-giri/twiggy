"""Runtime settings, read from environment variables (and backend/.env in local dev)."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Neon connection string. Neon gives "postgresql://..."; we normalise it to the psycopg driver.
    database_url: str = ""

    # Comma-separated list of browser origins allowed to call the API (the Vercel frontend).
    # /mcp is called server-to-server and does not depend on this.
    frontend_origins: str = "http://localhost:5173"

    environment: str = "development"

    @property
    def sqlalchemy_url(self) -> str:
        url = self.database_url
        for prefix in ("postgres://", "postgresql://"):
            if url.startswith(prefix):
                return "postgresql+psycopg://" + url[len(prefix) :]
        return url

    @property
    def cors_origins(self) -> list[str]:
        return [o.strip() for o in self.frontend_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
