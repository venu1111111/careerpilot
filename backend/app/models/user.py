"""
User account model.

Represents an authenticated CareerPilot user. Passwords are stored as
hashes only; plain-text passwords never belong in this table.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.mixins import TimestampMixin

if TYPE_CHECKING:
    from app.models.execution_history import ExecutionHistory
    from app.models.job_portal import JobPortal
    from app.models.resume import Resume
    from app.models.scheduler import Scheduler


class User(TimestampMixin, Base):
    """
    Application user with one-to-many ownership of resumes, portals,
    schedulers, and execution history records.
    """

    __tablename__ = "users"
    __table_args__ = (
        Index("ix_users_email", "email", unique=True),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    resumes: Mapped[list[Resume]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )
    job_portals: Mapped[list[JobPortal]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )
    schedulers: Mapped[list[Scheduler]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )
    execution_histories: Mapped[list[ExecutionHistory]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )
