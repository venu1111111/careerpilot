"""
Authentication request and response schemas.

Validates payloads for user registration, login, token issuance, and
safe user profile serialization (no password fields exposed).
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RegisterRequest(BaseModel):
    """Payload for creating a new user account."""

    email: EmailStr = Field(
        ...,
        description="Unique email address for the new account.",
        examples=["user@example.com"],
    )
    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="Plain-text password; hashed before persistence.",
    )


class LoginRequest(BaseModel):
    """Payload for authenticating an existing user."""

    email: EmailStr = Field(
        ...,
        description="Registered email address.",
        examples=["user@example.com"],
    )
    password: str = Field(
        ...,
        min_length=1,
        max_length=128,
        description="Account password.",
    )


class TokenResponse(BaseModel):
    """OAuth2-style bearer token returned after successful login."""

    access_token: str = Field(
        ...,
        description="JWT or opaque token used in the Authorization header.",
    )
    token_type: str = Field(
        default="bearer",
        description="Token scheme; typically ``bearer``.",
        examples=["bearer"],
    )


class UserResponse(BaseModel):
    """Public user profile returned to authenticated clients."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="Unique user identifier.")
    email: EmailStr = Field(..., description="User email address.")
    created_at: datetime = Field(
        ...,
        description="UTC timestamp when the account was created.",
    )
