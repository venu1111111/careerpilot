"""
Job portal credential model.

Stores per-user login details for external job boards. Passwords are kept
in ``encrypted_password`` ( ciphertext at rest ); decryption happens in a
dedicated security layer, not in the ORM.
"""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey, Index, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.user import User


class JobPortal(Base):
    """
    Linked job-board account for automated applications.

    ``notice_period`` is the user's notice period in days at this portal.
    ``enabled`` toggles whether automation should use this portal.
    """

    __tablename__ = "job_portals"
    __table_args__ = (
        Index("ix_job_portals_user_id", "user_id"),
        Index("ix_job_portals_user_id_portal_name", "user_id", "portal_name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    portal_name: Mapped[str] = mapped_column(String(128), nullable=False)
    username: Mapped[str] = mapped_column(String(255), nullable=False)
    encrypted_password: Mapped[str] = mapped_column(String(512), nullable=False)
    notice_period: Mapped[int] = mapped_column(Integer, nullable=False)
    enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    user: Mapped[User] = relationship(back_populates="job_portals")
