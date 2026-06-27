"""
FastAPI application entry point.

Creates the FastAPI instance, runs startup/shutdown lifecycle hooks,
initializes the SQLite database schema, and registers API routers.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.router import router as api_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine


@asynccontextmanager
async def lifespan(_: FastAPI):
    """
    Application lifespan handler.

    On startup, creates all SQLAlchemy tables that inherit from ``Base``.
    No tables exist yet; this hook is ready for future models.
    """
    Base.metadata.create_all(bind=engine)
    yield


# FastAPI application instance consumed by uvicorn (``app.main:app``).
app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
    lifespan=lifespan,
)

# Mount all HTTP routes defined under ``app/api/``.
app.include_router(api_router)
