"""
Authentication business logic.

Handles password hashing/verification and JWT access-token lifecycle.
No database or HTTP dependencies — callers persist users and expose routes.
"""

from datetime import UTC, datetime, timedelta
from typing import Any

import bcrypt
import jwt
from jwt.exceptions import InvalidTokenError as PyJWTInvalidTokenError

from app.core.config import settings


class InvalidTokenError(Exception):
    """Raised when a JWT is malformed, expired, or missing required claims."""


def hash_password(password: str) -> str:
    """
    Hash a plain-text password with bcrypt.

    Returns a UTF-8 string suitable for storing in ``User.password_hash``.
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Compare a plain-text password against a stored bcrypt hash.

    Returns ``True`` when the password matches, ``False`` otherwise.
    """
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8"),
    )


def create_access_token(
    user_id: int,
    *,
    expires_delta: timedelta | None = None,
) -> str:
    """
    Build a signed JWT access token for the given user.

    The token ``sub`` claim holds the user id as a string. Expiration defaults
    to ``settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES`` unless ``expires_delta``
    is provided.
    """
    now = datetime.now(UTC)
    expire = now + (
        expires_delta
        if expires_delta is not None
        else timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    payload: dict[str, Any] = {
        "sub": str(user_id),
        "iat": now,
        "exp": expire,
    }
    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )


def decode_access_token(token: str) -> dict[str, Any]:
    """
    Validate and decode a JWT access token.

    Returns the token payload (including ``sub``, ``iat``, and ``exp``).
    Raises ``InvalidTokenError`` when the token is invalid or expired.
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
        )
    except PyJWTInvalidTokenError as exc:
        raise InvalidTokenError("Invalid or expired token.") from exc

    if payload.get("sub") is None:
        raise InvalidTokenError("Token payload missing subject.")

    return payload
