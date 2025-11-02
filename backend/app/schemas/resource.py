"""
Pydantic schemas for Resource CRUD operations.
"""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field, HttpUrl

from app.models.resource import ResourceType


class ResourceBase(BaseModel):
    """Base resource schema with common fields."""

    title: str = Field(..., min_length=5, max_length=500, description="Resource title")
    description: Optional[str] = Field(None, max_length=2000, description="Resource description")
    resource_type: ResourceType = Field(..., description="Resource type")
    file_url: Optional[str] = Field(None, max_length=500, description="File path/URL for stored files")
    external_url: Optional[HttpUrl] = Field(None, description="External link URL")
    thumbnail_url: Optional[str] = Field(None, max_length=500, description="Thumbnail URL")
    tags: Optional[str] = Field(None, max_length=500, description="Comma-separated tags")
    duration_minutes: Optional[int] = Field(None, ge=0, description="Duration in minutes (for videos)")
    display_order: int = Field(default=0, ge=0, description="Display order")
    is_active: bool = Field(default=True, description="Active status")
    is_featured: bool = Field(default=False, description="Featured resource")


class ResourceCreate(ResourceBase):
    """Schema for creating a new resource."""

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Introduction to API Testing",
                "description": "Comprehensive guide to API testing best practices and tools.",
                "resource_type": "presentation",
                "file_url": "/uploads/resources/api-testing-intro.pdf",
                "tags": "api,testing,automation,rest",
                "display_order": 1,
                "is_active": True,
                "is_featured": True,
            }
        }


class ResourceUpdate(BaseModel):
    """Schema for updating a resource."""

    title: Optional[str] = Field(None, min_length=5, max_length=500)
    description: Optional[str] = Field(None, max_length=2000)
    resource_type: Optional[ResourceType] = None
    file_url: Optional[str] = Field(None, max_length=500)
    external_url: Optional[HttpUrl] = None
    thumbnail_url: Optional[str] = Field(None, max_length=500)
    tags: Optional[str] = Field(None, max_length=500)
    duration_minutes: Optional[int] = Field(None, ge=0)
    display_order: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None
    is_featured: Optional[bool] = None

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Updated: Introduction to API Testing",
                "tags": "api,testing,automation,rest,postman",
                "is_featured": True,
            }
        }


class ResourceResponse(ResourceBase):
    """Schema for resource response."""

    id: UUID = Field(..., description="Resource unique identifier")
    file_size_bytes: Optional[int] = Field(None, description="File size in bytes")
    mime_type: Optional[str] = Field(None, description="MIME type")
    created_by_id: UUID = Field(..., description="User who created this resource")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "title": "Introduction to API Testing",
                "description": "Comprehensive guide to API testing best practices.",
                "resource_type": "presentation",
                "file_url": "/uploads/resources/api-testing-intro.pdf",
                "external_url": None,
                "thumbnail_url": "/uploads/thumbnails/api-testing.jpg",
                "tags": "api,testing,automation,rest",
                "duration_minutes": None,
                "file_size_bytes": 2457600,
                "mime_type": "application/pdf",
                "display_order": 1,
                "is_active": True,
                "is_featured": True,
                "created_by_id": "223e4567-e89b-12d3-a456-426614174001",
                "created_at": "2025-10-01T09:00:00",
                "updated_at": "2025-11-01T10:30:00",
            }
        }
