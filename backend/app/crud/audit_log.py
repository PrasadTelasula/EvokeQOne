"""
CRUD operations for AuditLog model.
"""

import json
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit_log import ActionType, AuditLog, EntityType


async def create_audit_log(
    db: AsyncSession,
    action_type: ActionType,
    entity_type: EntityType,
    description: str,
    user_id: Optional[uuid.UUID] = None,
    entity_id: Optional[uuid.UUID] = None,
    changes: Optional[Dict[str, Any]] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
    request_path: Optional[str] = None,
    success: bool = True,
    error_message: Optional[str] = None,
) -> AuditLog:
    """Create an audit log entry."""
    audit_log = AuditLog(
        action_type=action_type,
        entity_type=entity_type,
        entity_id=entity_id,
        user_id=user_id,
        description=description,
        changes=json.dumps(changes) if changes else None,
        ip_address=ip_address,
        user_agent=user_agent,
        request_path=request_path,
        success=success,
        error_message=error_message,
    )
    db.add(audit_log)
    await db.commit()
    await db.refresh(audit_log)
    return audit_log


async def get_audit_log(db: AsyncSession, log_id: uuid.UUID) -> Optional[AuditLog]:
    """Get an audit log entry by ID."""
    result = await db.execute(select(AuditLog).where(AuditLog.id == log_id))
    return result.scalar_one_or_none()


async def get_audit_logs(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 100,
    user_id: Optional[uuid.UUID] = None,
    entity_type: Optional[EntityType] = None,
    action_type: Optional[ActionType] = None,
    success_only: Optional[bool] = None,
) -> List[AuditLog]:
    """Get audit log entries."""
    query = select(AuditLog).order_by(AuditLog.created_at.desc())

    if user_id:
        query = query.where(AuditLog.user_id == user_id)

    if entity_type:
        query = query.where(AuditLog.entity_type == entity_type)

    if action_type:
        query = query.where(AuditLog.action_type == action_type)

    if success_only is not None:
        query = query.where(AuditLog.success == success_only)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_entity_audit_trail(
    db: AsyncSession, entity_type: EntityType, entity_id: uuid.UUID
) -> List[AuditLog]:
    """Get complete audit trail for a specific entity."""
    result = await db.execute(
        select(AuditLog)
        .where(AuditLog.entity_type == entity_type)
        .where(AuditLog.entity_id == entity_id)
        .order_by(AuditLog.created_at.desc())
    )
    return list(result.scalars().all())
