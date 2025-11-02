"""
Pydantic schemas for Update/Announcement CRUD operations.
"""

from datetime import date, datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field

from app.models.update import UpdatePriority


class UpdateBase(BaseModel):
    """Base update schema with common fields."""

    title: str = Field(..., min_length=5, max_length=500, description="Update title")
    content: str = Field(..., min_length=10, description="Update content/message")
    priority: UpdatePriority = Field(
        default=UpdatePriority.MEDIUM, description="Priority level"
    )
    published_date: date = Field(..., description="Publication date")
    display_order: int = Field(default=0, ge=0, description="Display order")
    is_active: bool = Field(default=True, description="Active status")


class UpdateCreate(UpdateBase):
    """Schema for creating a new update."""

    class Config:
        json_schema_extra = {
            "example": {
                "title": "New QA Automation Framework Released",
                "content": "We're excited to announce the release of our new automation framework...",
                "priority": "high",
                "published_date": "2025-11-01",
                "display_order": 1,
                "is_active": True,
            }
        }


class UpdateUpdate(BaseModel):
    """Schema for updating an update."""

    title: Optional[str] = Field(None, min_length=5, max_length=500)
    content: Optional[str] = Field(None, min_length=10)
    priority: Optional[UpdatePriority] = None
    published_date: Optional[date] = None
    display_order: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Updated Framework Release Notes",
                "priority": "urgent",
                "is_active": True,
            }
        }


class UpdateResponse(UpdateBase):
    """Schema for update response."""

    id: UUID = Field(..., description="Update unique identifier")
    created_by_id: UUID = Field(..., description="User who created this update")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "title": "New QA Automation Framework Released",
                "content": "We're excited to announce the release of our new automation framework...",
                "priority": "high",
                "published_date": "2025-11-01",
                "display_order": 1,
                "is_active": True,
                "created_by_id": "223e4567-e89b-12d3-a456-426614174001",
                "created_at": "2025-10-01T09:00:00",
                "updated_at": "2025-11-01T10:30:00",
            }
        }
