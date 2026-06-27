"""
Application settings loaded from environment variables and optional ``.env`` file.

Uses pydantic-settings so values are validated at import time and can be
overridden without code changes (e.g. ``DATABASE_URL`` for SQLite).
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed configuration for the CareerPilot backend."""

    # Read from ``.env`` in the working directory when present.
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # Display name used in API metadata and health responses.
    APP_NAME: str = "CareerPilot"

    # Enables FastAPI debug mode and verbose error responses when True.
    DEBUG: bool = True

    # SQLAlchemy connection string; default uses a local SQLite file.
    DATABASE_URL: str = "sqlite:///./careerpilot.db"


# Singleton settings object imported throughout the application.
settings = Settings()
