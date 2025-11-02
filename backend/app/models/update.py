"""
Update/Announcement SQLAlchemy model.
"""

import enum
import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import Date, Enum as SQLEnum, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.user import User


class UpdatePriority(str, enum.Enum):
    """Priority levels for updates."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Update(Base):
    """
    Update/Announcement model for news and important information.
    """

    __tablename__ = "updates"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True
    )

    # Content
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    priority: Mapped[UpdatePriority] = mapped_column(
        SQLEnum(UpdatePriority), default=UpdatePriority.MEDIUM, nullable=False
    )

    # Publishing
    published_date: Mapped[datetime] = mapped_column(
        Date, default=lambda: datetime.now(timezone.utc).date(), nullable=False
    )
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    display_order: Mapped[int] = mapped_column(default=0, nullable=False)

    # Audit trail
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False
    )
    created_by: Mapped["User"] = relationship("User", foreign_keys=[created_by_id])

    def __repr__(self) -> str:
        return f"<Update {self.title} ({self.priority.value})>"
