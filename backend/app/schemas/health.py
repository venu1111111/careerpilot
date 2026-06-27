"""
Response schema for the health check endpoint.

Defines the JSON shape returned by ``GET /health`` so OpenAPI docs
and clients receive a consistent, validated structure.
"""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Payload returned when the service is running and reachable."""

    status: str = Field(
        ...,
        description="Operational status of the service.",
        examples=["healthy"],
    )
    service: str = Field(
        ...,
        description="Name of the running service.",
        examples=["CareerPilot"],
    )
