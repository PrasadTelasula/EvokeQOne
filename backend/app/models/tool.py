"""
Tool SQLAlchemy model for QA tools catalog.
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


class ToolCategory(str, enum.Enum):
    """Categories for QA tools."""

    AUTOMATION = "automation"
    PERFORMANCE = "performance"
    SECURITY = "security"
    API_TESTING = "api_testing"
    MOBILE = "mobile"
    ACCESSIBILITY = "accessibility"
    CI_CD = "ci_cd"
    OTHER = "other"


class Tool(Base):
    """
    Tool model for QA tools catalog.
    """

    __tablename__ = "tools"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True
    )

    # Tool information
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    category: Mapped[ToolCategory] = mapped_column(
        SQLEnum(ToolCategory), nullable=False
    )

    # Resources
    icon_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    documentation_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    website_url: Mapped[str | None] = mapped_column(String(500), nullable=True)

    # Display settings
    display_order: Mapped[int] = mapped_column(default=0, nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    is_featured: Mapped[bool] = mapped_column(default=False, nullable=False)

    # Audit trail
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False
    )
    created_by: Mapped["User"] = relationship("User", foreign_keys=[created_by_id])

    def __repr__(self) -> str:
        return f"<Tool {self.name} ({self.category.value})>"
