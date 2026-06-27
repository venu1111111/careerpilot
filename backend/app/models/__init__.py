"""
SQLAlchemy ORM model definitions.

Import all models here so they register with ``Base.metadata`` before
``create_all()`` runs at application startup.
"""

from app.models.execution_history import ExecutionHistory
from app.models.job_portal import JobPortal
from app.models.resume import Resume
from app.models.scheduler import Scheduler
from app.models.user import User

__all__ = [
    "User",
    "Resume",
    "JobPortal",
    "Scheduler",
    "ExecutionHistory",
]
