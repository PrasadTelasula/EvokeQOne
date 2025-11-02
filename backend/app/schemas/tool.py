"""
Pydantic schemas for Tool CRUD operations.
"""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field, HttpUrl

from app.models.tool import ToolCategory


class ToolBase(BaseModel):
    """Base tool schema with common fields."""

    name: str = Field(..., min_length=2, max_length=255, description="Tool name")
    description: str = Field(..., min_length=10, description="Tool description")
    category: ToolCategory = Field(..., description="Tool category")
    icon_url: Optional[str] = Field(None, max_length=500, description="Icon URL")
    documentation_url: Optional[HttpUrl] = Field(None, description="Documentation URL")
    website_url: Optional[HttpUrl] = Field(None, description="Official website URL")
    display_order: int = Field(default=0, ge=0, description="Display order")
    is_active: bool = Field(default=True, description="Active status")
    is_featured: bool = Field(default=False, description="Featured tool")


class ToolCreate(ToolBase):
    """Schema for creating a new tool."""

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Selenium WebDriver",
                "description": "Industry-standard browser automation framework for web application testing.",
                "category": "automation",
                "icon_url": "/uploads/tools/selenium.svg",
                "documentation_url": "https://www.selenium.dev/documentation/",
                "website_url": "https://www.selenium.dev/",
                "display_order": 1,
                "is_active": True,
                "is_featured": True,
            }
        }


class ToolUpdate(BaseModel):
    """Schema for updating a tool."""

    name: Optional[str] = Field(None, min_length=2, max_length=255)
    description: Optional[str] = Field(None, min_length=10)
    category: Optional[ToolCategory] = None
    icon_url: Optional[str] = Field(None, max_length=500)
    documentation_url: Optional[HttpUrl] = None
    website_url: Optional[HttpUrl] = None
    display_order: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None
    is_featured: Optional[bool] = None

    class Config:
        json_schema_extra = {
            "example": {
                "description": "Updated description with latest features.",
                "is_featured": True,
                "display_order": 2,
            }
        }


class ToolResponse(ToolBase):
    """Schema for tool response."""

    id: UUID = Field(..., description="Tool unique identifier")
    created_by_id: UUID = Field(..., description="User who created this tool")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "name": "Selenium WebDriver",
                "description": "Industry-standard browser automation framework.",
                "category": "automation",
                "icon_url": "/uploads/tools/selenium.svg",
                "documentation_url": "https://www.selenium.dev/documentation/",
                "website_url": "https://www.selenium.dev/",
                "display_order": 1,
                "is_active": True,
                "is_featured": True,
                "created_by_id": "223e4567-e89b-12d3-a456-426614174001",
                "created_at": "2025-10-01T09:00:00",
                "updated_at": "2025-11-01T10:30:00",
            }
        }
