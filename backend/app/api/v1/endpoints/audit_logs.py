"""
API endpoints for audit log retrieval.

Audit logs are read-only and created automatically by the system.
"""

from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, require_admin
from app.crud import audit_log as crud
from app.models.audit_log import ActionType, EntityType
from app.models.user import User
from app.schemas.audit_log import AuditLogResponse
from app.core.exceptions import NotFoundException

router = APIRouter()


@router.get("/", response_model=List[AuditLogResponse])
async def get_audit_logs(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum records to return"),
    user_id: Optional[UUID] = Query(None, description="Filter by user ID"),
    entity_type: Optional[EntityType] = Query(None, description="Filter by entity type"),
    action_type: Optional[ActionType] = Query(None, description="Filter by action type"),
    success_only: Optional[bool] = Query(None, description="Filter by success status"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    """
    Get audit logs with optional filtering.

    Requires admin role.

    Query Parameters:
    - skip: Number of records to skip (for pagination)
    - limit: Maximum number of records to return (max 1000)
    - user_id: Filter logs by user who performed the action
    - entity_type: Filter by type of entity (user, team_member, update, etc.)
    - action_type: Filter by action (create, update, delete, login, etc.)
    - success_only: If true, return only successful actions

    Returns audit logs ordered by creation timestamp (newest first).
    """
    logs = await crud.get_audit_logs(
        db=db,
        skip=skip,
        limit=limit,
        user_id=user_id,
        entity_type=entity_type,
        action_type=action_type,
        success_only=success_only,
    )
    return logs


@router.get("/{log_id}", response_model=AuditLogResponse)
async def get_audit_log(
    log_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    """
    Get a specific audit log entry by ID.

    Requires admin role.

    Path Parameters:
    - log_id: UUID of the audit log entry

    Returns audit log details including full change history.
    """
    log = await crud.get_audit_log(db=db, log_id=log_id)
    if not log:
        raise NotFoundException(detail=f"Audit log with ID {log_id} not found")
    return log


@router.get("/entity/{entity_type}/{entity_id}", response_model=List[AuditLogResponse])
async def get_entity_audit_trail(
    entity_type: EntityType,
    entity_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    """
    Get complete audit trail for a specific entity.

    Requires admin role.

    Path Parameters:
    - entity_type: Type of entity (user, team_member, update, etc.)
    - entity_id: UUID of the entity

    Returns all audit log entries for the specified entity,
    ordered by timestamp (newest first).
    """
    logs = await crud.get_entity_audit_trail(
        db=db,
        entity_type=entity_type,
        entity_id=entity_id,
    )
    return logs
