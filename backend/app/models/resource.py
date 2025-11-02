"""
Resource SQLAlchemy model for training materials.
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


class ResourceType(str, enum.Enum):
    """Types of resources."""

    PRESENTATION = "presentation"  # pptx, pdf
    VIDEO = "video"  # mp4
    DOCUMENT = "document"  # docx, pdf
    LINK = "link"  # External URL
    OTHER = "other"


class Resource(Base):
    """
    Resource model for training materials and documentation.
    """

    __tablename__ = "resources"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True
    )

    # Content
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    resource_type: Mapped[ResourceType] = mapped_column(
        SQLEnum(ResourceType), nullable=False
    )

    # File/Link information
    file_url: Mapped[str | None] = mapped_column(String(500), nullable=True)  # Stored file path
    external_url: Mapped[str | None] = mapped_column(String(500), nullable=True)  # External link
    thumbnail_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    file_size_bytes: Mapped[int | None] = mapped_column(nullable=True)
    mime_type: Mapped[str | None] = mapped_column(String(100), nullable=True)

    # Metadata
    tags: Mapped[str | None] = mapped_column(String(500), nullable=True)  # Comma-separated tags
    duration_minutes: Mapped[int | None] = mapped_column(nullable=True)  # For videos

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
        return f"<Resource {self.title} ({self.resource_type.value})>"
