"""
Pydantic request and response schemas.

Schemas validate and serialize HTTP payloads independently of ORM models.
Import response models from submodules (e.g. ``app.schemas.health``).
"""

from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)

__all__ = [
    "RegisterRequest",
    "LoginRequest",
    "TokenResponse",
    "UserResponse",
]
