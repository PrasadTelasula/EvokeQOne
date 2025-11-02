"""
Pydantic schemas for Team Member CRUD operations.
"""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field, HttpUrl


class TeamMemberBase(BaseModel):
    """Base team member schema with common fields."""

    full_name: str = Field(..., min_length=2, max_length=255, description="Team member full name")
    role: str = Field(..., min_length=2, max_length=255, description="Role title (e.g., QA Lead)")
    bio: Optional[str] = Field(None, max_length=1000, description="Brief biography")
    email: Optional[str] = Field(None, max_length=255, description="Contact email address")
    linkedin_url: Optional[HttpUrl] = Field(None, description="LinkedIn profile URL")
    photo_url: Optional[str] = Field(None, max_length=500, description="Profile photo URL")
    display_order: int = Field(default=0, ge=0, description="Display order (lower numbers first)")
    is_active: bool = Field(default=True, description="Active status")


class TeamMemberCreate(TeamMemberBase):
    """Schema for creating a new team member."""

    class Config:
        json_schema_extra = {
            "example": {
                "full_name": "John Doe",
                "role": "QA Senior Director",
                "bio": "Experienced QA leader with 15+ years in software testing.",
                "email": "john.doe@evoketech.com",
                "linkedin_url": "https://www.linkedin.com/in/johndoe",
                "photo_url": "/uploads/profiles/john-doe.jpg",
                "display_order": 1,
                "is_active": True,
            }
        }


class TeamMemberUpdate(BaseModel):
    """Schema for updating a team member."""

    full_name: Optional[str] = Field(None, min_length=2, max_length=255)
    role: Optional[str] = Field(None, min_length=2, max_length=255)
    bio: Optional[str] = Field(None, max_length=1000)
    email: Optional[str] = Field(None, max_length=255)
    linkedin_url: Optional[HttpUrl] = None
    photo_url: Optional[str] = Field(None, max_length=500)
    display_order: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None

    class Config:
        json_schema_extra = {
            "example": {
                "role": "Senior QA Director",
                "bio": "Updated biography with recent accomplishments.",
                "is_active": True,
            }
        }


class TeamMemberResponse(TeamMemberBase):
    """Schema for team member response."""

    id: UUID = Field(..., description="Team member unique identifier")
    created_by_id: UUID = Field(..., description="User who created this team member")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "full_name": "John Doe",
                "role": "QA Senior Director",
                "bio": "Experienced QA leader with 15+ years in software testing.",
                "email": "john.doe@evoketech.com",
                "linkedin_url": "https://www.linkedin.com/in/johndoe",
                "photo_url": "/uploads/profiles/john-doe.jpg",
                "display_order": 1,
                "is_active": True,
                "created_by_id": "223e4567-e89b-12d3-a456-426614174001",
                "created_at": "2025-10-01T09:00:00",
                "updated_at": "2025-11-01T10:30:00",
            }
        }


class TeamMemberReorder(BaseModel):
    """Schema for reordering team members."""

    team_member_ids: list[UUID] = Field(
        ...,
        min_length=1,
        description="List of team member IDs in desired display order",
    )

    class Config:
        json_schema_extra = {
            "example": {
                "team_member_ids": [
                    "123e4567-e89b-12d3-a456-426614174000",
                    "223e4567-e89b-12d3-a456-426614174001",
                    "323e4567-e89b-12d3-a456-426614174002",
                ]
            }
        }
