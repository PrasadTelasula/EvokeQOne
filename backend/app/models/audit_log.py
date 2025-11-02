"""
Audit Log SQLAlchemy model for tracking all admin actions.
"""

import enum
import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Enum as SQLEnum, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.user import User


class ActionType(str, enum.Enum):
    """Types of actions to log."""

    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    LOGIN = "login"
    LOGOUT = "logout"
    FAILED_LOGIN = "failed_login"
    PASSWORD_CHANGE = "password_change"
    ROLE_CHANGE = "role_change"
    STATUS_CHANGE = "status_change"
    FILE_UPLOAD = "file_upload"
    FILE_DELETE = "file_delete"


class EntityType(str, enum.Enum):
    """Types of entities being modified."""

    USER = "user"
    TEAM_MEMBER = "team_member"
    UPDATE = "update"
    TOOL = "tool"
    RESOURCE = "resource"
    RESEARCH = "research"
    SYSTEM = "system"


class AuditLog(Base):
    """
    Audit log model for tracking all admin actions.

    Provides complete audit trail for security and compliance.
    """

    __tablename__ = "audit_logs"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True
    )

    # Action details
    action_type: Mapped[ActionType] = mapped_column(SQLEnum(ActionType), nullable=False)
    entity_type: Mapped[EntityType] = mapped_column(SQLEnum(EntityType), nullable=False)
    entity_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), nullable=True
    )  # ID of the affected entity

    # User who performed the action
    user_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=True
    )  # Nullable for failed login attempts
    user: Mapped["User | None"] = relationship("User", foreign_keys=[user_id])

    # Details
    description: Mapped[str] = mapped_column(Text, nullable=False)
    changes: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )  # JSON string of before/after values

    # Request metadata
    ip_address: Mapped[str | None] = mapped_column(String(45), nullable=True)  # IPv6 support
    user_agent: Mapped[str | None] = mapped_column(String(500), nullable=True)
    request_path: Mapped[str | None] = mapped_column(String(500), nullable=True)

    # Status
    success: Mapped[bool] = mapped_column(default=True, nullable=False)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)

    def __repr__(self) -> str:
        return f"<AuditLog {self.action_type.value} on {self.entity_type.value}>"
