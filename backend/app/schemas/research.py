"""
Pydantic schemas for Research CRUD operations.
"""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field

from app.models.research import ResearchStatus


class ResearchBase(BaseModel):
    """Base research schema with common fields."""

    title: str = Field(..., min_length=5, max_length=500, description="Research topic title")
    description: str = Field(..., min_length=10, description="Research description")
    objectives: Optional[str] = Field(None, description="Research objectives")
    findings: Optional[str] = Field(None, description="Research findings")
    status: ResearchStatus = Field(default=ResearchStatus.PLANNED, description="Research status")
    assigned_to_id: Optional[UUID] = Field(None, description="User ID assigned to this research")
    related_resources: Optional[str] = Field(
        None, description="Related resource IDs or URLs (JSON array)"
    )
    display_order: int = Field(default=0, ge=0, description="Display order")
    is_active: bool = Field(default=True, description="Active status")


class ResearchCreate(ResearchBase):
    """Schema for creating new research."""

    class Config:
        json_schema_extra = {
            "example": {
                "title": "AI-Powered Test Case Generation",
                "description": "Research on using machine learning to automatically generate test cases.",
                "objectives": "Evaluate feasibility and effectiveness of AI test generation tools.",
                "status": "in_progress",
                "assigned_to_id": "323e4567-e89b-12d3-a456-426614174002",
                "display_order": 1,
                "is_active": True,
            }
        }


class ResearchUpdate(BaseModel):
    """Schema for updating research."""

    title: Optional[str] = Field(None, min_length=5, max_length=500)
    description: Optional[str] = Field(None, min_length=10)
    objectives: Optional[str] = None
    findings: Optional[str] = None
    status: Optional[ResearchStatus] = None
    assigned_to_id: Optional[UUID] = None
    related_resources: Optional[str] = None
    display_order: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None

    class Config:
        json_schema_extra = {
            "example": {
                "status": "completed",
                "findings": "AI tools show 40% improvement in test coverage with minimal false positives.",
            }
        }


class ResearchResponse(ResearchBase):
    """Schema for research response."""

    id: UUID = Field(..., description="Research unique identifier")
    created_by_id: UUID = Field(..., description="User who created this research")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "title": "AI-Powered Test Case Generation",
                "description": "Research on using machine learning to generate test cases.",
                "objectives": "Evaluate feasibility and effectiveness of AI test generation tools.",
                "findings": "AI tools show 40% improvement in test coverage.",
                "status": "completed",
                "assigned_to_id": "323e4567-e89b-12d3-a456-426614174002",
                "related_resources": '["res-1", "res-2"]',
                "display_order": 1,
                "is_active": True,
                "created_by_id": "223e4567-e89b-12d3-a456-426614174001",
                "created_at": "2025-09-01T09:00:00",
                "updated_at": "2025-11-01T10:30:00",
            }
        }
