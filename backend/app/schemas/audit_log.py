"""
Pydantic schemas for Audit Log operations.
"""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field

from app.models.audit_log import ActionType, EntityType


class AuditLogFilters(BaseModel):
    """Schema for filtering audit logs."""

    user_id: Optional[UUID] = Field(None, description="Filter by user ID")
    action_type: Optional[ActionType] = Field(None, description="Filter by action type")
    entity_type: Optional[EntityType] = Field(None, description="Filter by entity type")
    entity_id: Optional[UUID] = Field(None, description="Filter by entity ID")
    start_date: Optional[datetime] = Field(None, description="Filter logs after this date")
    end_date: Optional[datetime] = Field(None, description="Filter logs before this date")
    success: Optional[bool] = Field(None, description="Filter by success status")
    skip: int = Field(default=0, ge=0, description="Number of records to skip")
    limit: int = Field(default=100, ge=1, le=1000, description="Maximum records to return")

    class Config:
        json_schema_extra = {
            "example": {
                "action_type": "create",
                "entity_type": "team_member",
                "start_date": "2025-10-01T00:00:00",
                "end_date": "2025-11-01T23:59:59",
                "skip": 0,
                "limit": 50,
            }
        }


class AuditLogResponse(BaseModel):
    """Schema for audit log response."""

    id: UUID = Field(..., description="Audit log unique identifier")
    action_type: ActionType = Field(..., description="Type of action performed")
    entity_type: EntityType = Field(..., description="Type of entity affected")
    entity_id: Optional[UUID] = Field(None, description="ID of affected entity")
    user_id: Optional[UUID] = Field(None, description="User who performed the action")
    description: str = Field(..., description="Action description")
    changes: Optional[str] = Field(None, description="JSON string of before/after values")
    ip_address: Optional[str] = Field(None, description="IP address of requester")
    user_agent: Optional[str] = Field(None, description="User agent string")
    request_path: Optional[str] = Field(None, description="Request path")
    success: bool = Field(..., description="Whether action was successful")
    error_message: Optional[str] = Field(None, description="Error message if failed")
    created_at: datetime = Field(..., description="Timestamp of the action")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "action_type": "create",
                "entity_type": "team_member",
                "entity_id": "223e4567-e89b-12d3-a456-426614174001",
                "user_id": "323e4567-e89b-12d3-a456-426614174002",
                "description": "Created team member: John Doe",
                "changes": '{"before": null, "after": {"full_name": "John Doe", "role": "QA Lead"}}',
                "ip_address": "192.168.1.100",
                "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "request_path": "/api/v1/team-members",
                "success": True,
                "error_message": None,
                "created_at": "2025-11-01T10:30:00",
            }
        }


class AuditLogCreate(BaseModel):
    """Schema for creating audit log entry (internal use)."""

    action_type: ActionType
    entity_type: EntityType
    entity_id: Optional[UUID] = None
    user_id: Optional[UUID] = None
    description: str
    changes: Optional[str] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    request_path: Optional[str] = None
    success: bool = True
    error_message: Optional[str] = None
