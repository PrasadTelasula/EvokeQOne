"""
Audit logging service for tracking all CRUD operations.

This service provides centralized audit logging functionality that captures
user actions, changes, and metadata for compliance and security monitoring.
"""

import json
from typing import Any, Optional
from uuid import UUID

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.audit_log import create_audit_log
from app.models.audit_log import ActionType, AuditLog, EntityType
from app.models.user import User


def extract_client_info(request: Request) -> tuple[Optional[str], Optional[str]]:
    """
    Extract client IP address and user agent from request.

    Args:
        request: FastAPI request object

    Returns:
        Tuple of (ip_address, user_agent)
    """
    # Get IP address (handle proxies)
    ip_address = request.client.host if request.client else None
    if "x-forwarded-for" in request.headers:
        ip_address = request.headers["x-forwarded-for"].split(",")[0].strip()
    elif "x-real-ip" in request.headers:
        ip_address = request.headers["x-real-ip"]

    # Get user agent
    user_agent = request.headers.get("user-agent")

    return ip_address, user_agent


async def log_action(
    db: AsyncSession,
    action_type: ActionType,
    entity_type: EntityType,
    description: str,
    user: Optional[User] = None,
    entity_id: Optional[UUID] = None,
    old_values: Optional[dict[str, Any]] = None,
    new_values: Optional[dict[str, Any]] = None,
    request: Optional[Request] = None,
    success: bool = True,
    error_message: Optional[str] = None,
) -> AuditLog:
    """
    Log an audit trail entry for an action.

    Args:
        db: Database session
        action_type: Type of action performed (create, update, delete, etc.)
        entity_type: Type of entity affected
        description: Human-readable description of the action
        user: User who performed the action (optional for failed logins)
        entity_id: UUID of the affected entity
        old_values: Dictionary of field values before the change
        new_values: Dictionary of field values after the change
        request: FastAPI request object to extract IP/user agent
        success: Whether the action was successful
        error_message: Error message if action failed

    Returns:
        Created AuditLog object

    Example:
        await log_action(
            db=db,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TEAM_MEMBER,
            description=f"Created team member: {member.full_name}",
            user=current_user,
            entity_id=member.id,
            new_values={"full_name": member.full_name, "role": member.role},
            request=request,
        )
    """
    # Extract client information if request is provided
    ip_address, user_agent = None, None
    request_path = None
    if request:
        ip_address, user_agent = extract_client_info(request)
        request_path = request.url.path

    # Build changes dictionary
    changes = None
    if old_values is not None or new_values is not None:
        changes = {
            "before": old_values or {},
            "after": new_values or {},
        }

    # Create audit log entry
    return await create_audit_log(
        db=db,
        action_type=action_type,
        entity_type=entity_type,
        description=description,
        user_id=user.id if user else None,
        entity_id=entity_id,
        changes=changes,
        ip_address=ip_address,
        user_agent=user_agent,
        request_path=request_path,
        success=success,
        error_message=error_message,
    )


async def log_create(
    db: AsyncSession,
    entity_type: EntityType,
    entity_id: UUID,
    entity_data: dict[str, Any],
    user: User,
    entity_name: str,
    request: Optional[Request] = None,
) -> AuditLog:
    """
    Convenience method for logging CREATE actions.

    Args:
        db: Database session
        entity_type: Type of entity created
        entity_id: UUID of created entity
        entity_data: Dictionary of entity fields
        user: User who created the entity
        entity_name: Display name of the entity
        request: FastAPI request object

    Returns:
        Created AuditLog object
    """
    return await log_action(
        db=db,
        action_type=ActionType.CREATE,
        entity_type=entity_type,
        description=f"Created {entity_type.value}: {entity_name}",
        user=user,
        entity_id=entity_id,
        new_values=entity_data,
        request=request,
    )


async def log_update(
    db: AsyncSession,
    entity_type: EntityType,
    entity_id: UUID,
    old_data: dict[str, Any],
    new_data: dict[str, Any],
    user: User,
    entity_name: str,
    request: Optional[Request] = None,
) -> AuditLog:
    """
    Convenience method for logging UPDATE actions.

    Args:
        db: Database session
        entity_type: Type of entity updated
        entity_id: UUID of updated entity
        old_data: Dictionary of old field values
        new_data: Dictionary of new field values
        user: User who updated the entity
        entity_name: Display name of the entity
        request: FastAPI request object

    Returns:
        Created AuditLog object
    """
    return await log_action(
        db=db,
        action_type=ActionType.UPDATE,
        entity_type=entity_type,
        description=f"Updated {entity_type.value}: {entity_name}",
        user=user,
        entity_id=entity_id,
        old_values=old_data,
        new_values=new_data,
        request=request,
    )


async def log_delete(
    db: AsyncSession,
    entity_type: EntityType,
    entity_id: UUID,
    entity_data: dict[str, Any],
    user: User,
    entity_name: str,
    request: Optional[Request] = None,
) -> AuditLog:
    """
    Convenience method for logging DELETE actions.

    Args:
        db: Database session
        entity_type: Type of entity deleted
        entity_id: UUID of deleted entity
        entity_data: Dictionary of entity fields before deletion
        user: User who deleted the entity
        entity_name: Display name of the entity
        request: FastAPI request object

    Returns:
        Created AuditLog object
    """
    return await log_action(
        db=db,
        action_type=ActionType.DELETE,
        entity_type=entity_type,
        description=f"Deleted {entity_type.value}: {entity_name}",
        user=user,
        entity_id=entity_id,
        old_values=entity_data,
        request=request,
    )


async def log_login(
    db: AsyncSession,
    user: User,
    request: Optional[Request] = None,
    success: bool = True,
    error_message: Optional[str] = None,
) -> AuditLog:
    """
    Log user login attempt.

    Args:
        db: Database session
        user: User attempting to log in
        request: FastAPI request object
        success: Whether login was successful
        error_message: Error message if login failed

    Returns:
        Created AuditLog object
    """
    action_type = ActionType.LOGIN if success else ActionType.FAILED_LOGIN
    description = f"{'Successful' if success else 'Failed'} login attempt for {user.email}"

    return await log_action(
        db=db,
        action_type=action_type,
        entity_type=EntityType.SYSTEM,
        description=description,
        user=user if success else None,
        request=request,
        success=success,
        error_message=error_message,
    )


async def log_logout(
    db: AsyncSession,
    user: User,
    request: Optional[Request] = None,
) -> AuditLog:
    """
    Log user logout.

    Args:
        db: Database session
        user: User logging out
        request: FastAPI request object

    Returns:
        Created AuditLog object
    """
    return await log_action(
        db=db,
        action_type=ActionType.LOGOUT,
        entity_type=EntityType.SYSTEM,
        description=f"User logged out: {user.email}",
        user=user,
        request=request,
    )


async def log_file_upload(
    db: AsyncSession,
    user: User,
    filename: str,
    file_size: int,
    mime_type: str,
    entity_type: EntityType,
    entity_id: Optional[UUID] = None,
    request: Optional[Request] = None,
) -> AuditLog:
    """
    Log file upload action.

    Args:
        db: Database session
        user: User uploading the file
        filename: Name of uploaded file
        file_size: Size of file in bytes
        mime_type: MIME type of file
        entity_type: Type of entity the file is associated with
        entity_id: UUID of associated entity
        request: FastAPI request object

    Returns:
        Created AuditLog object
    """
    return await log_action(
        db=db,
        action_type=ActionType.FILE_UPLOAD,
        entity_type=entity_type,
        description=f"Uploaded file: {filename} ({file_size} bytes)",
        user=user,
        entity_id=entity_id,
        new_values={
            "filename": filename,
            "file_size": file_size,
            "mime_type": mime_type,
        },
        request=request,
    )


async def log_file_delete(
    db: AsyncSession,
    user: User,
    filename: str,
    entity_type: EntityType,
    entity_id: Optional[UUID] = None,
    request: Optional[Request] = None,
) -> AuditLog:
    """
    Log file deletion action.

    Args:
        db: Database session
        user: User deleting the file
        filename: Name of deleted file
        entity_type: Type of entity the file was associated with
        entity_id: UUID of associated entity
        request: FastAPI request object

    Returns:
        Created AuditLog object
    """
    return await log_action(
        db=db,
        action_type=ActionType.FILE_DELETE,
        entity_type=entity_type,
        description=f"Deleted file: {filename}",
        user=user,
        entity_id=entity_id,
        old_values={"filename": filename},
        request=request,
    )
