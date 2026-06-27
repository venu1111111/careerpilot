"""
Root API router.

Combines feature-specific routers (health, and future modules) into a
single router that ``app.main`` mounts on the FastAPI application.
"""

from fastapi import APIRouter

from app.api.auth import router as auth_router
from app.api.health import router as health_router

# Top-level router included by ``app.main`` with no URL prefix.
router = APIRouter()

router.include_router(health_router)
router.include_router(auth_router)
