"""
Health check route.

Exposes ``GET /health`` so load balancers, Docker, and monitoring tools
can verify the API process is up without hitting business endpoints.
"""

from fastapi import APIRouter

from app.core.config import settings
from app.schemas.health import HealthResponse

router = APIRouter(tags=["health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Service health check",
)
def health_check() -> HealthResponse:
    """Return a simple status payload confirming the service is healthy."""
    return HealthResponse(status="healthy", service=settings.APP_NAME)
