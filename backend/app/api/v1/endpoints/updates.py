"""
API endpoints for updates/announcements management.
"""

from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_active_user, get_db, require_admin_or_lead
from app.crud import update as crud
from app.models.audit_log import EntityType
from app.models.update import UpdatePriority
from app.models.user import User
from app.schemas.update import UpdateCreate, UpdateResponse, UpdateUpdate
from app.core.exceptions import NotFoundException
from app.services.audit import log_create, log_delete, log_update

router = APIRouter()


@router.get("/", response_model=List[UpdateResponse])
async def get_updates(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    priority: Optional[UpdatePriority] = None,
    db: AsyncSession = Depends(get_db),
):
    """Get all updates with optional filtering."""
    updates = await crud.get_updates(
        db=db, skip=skip, limit=limit, active_only=active_only, priority=priority
    )
    return updates


@router.get("/{update_id}", response_model=UpdateResponse)
async def get_update(
    update_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """Get a specific update by ID."""
    update = await crud.get_update(db=db, update_id=update_id)
    if not update:
        raise NotFoundException(detail=f"Update with ID {update_id} not found")
    return update


@router.post("/", response_model=UpdateResponse, status_code=status.HTTP_201_CREATED)
async def create_update(
    update_in: UpdateCreate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Create a new update/announcement."""
    update = await crud.create_update(
        db=db,
        update_in=update_in,
        created_by_id=current_user.id,
    )

    await log_create(
        db=db,
        entity_type=EntityType.UPDATE,
        entity_id=update.id,
        entity_data=update_in.model_dump(),
        user=current_user,
        entity_name=update.title,
        request=request,
    )

    return update


@router.put("/{update_id}", response_model=UpdateResponse)
async def update_update(
    update_id: UUID,
    update_in: UpdateUpdate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Update an existing update/announcement."""
    existing = await crud.get_update(db=db, update_id=update_id)
    if not existing:
        raise NotFoundException(detail=f"Update with ID {update_id} not found")

    old_data = {"title": existing.title, "priority": existing.priority.value}
    updated = await crud.update_update(db=db, update_id=update_id, update_in=update_in)
    new_data = update_in.model_dump(exclude_unset=True)

    await log_update(
        db=db,
        entity_type=EntityType.UPDATE,
        entity_id=update_id,
        old_data=old_data,
        new_data=new_data,
        user=current_user,
        entity_name=updated.title,
        request=request,
    )

    return updated


@router.delete("/{update_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_update(
    update_id: UUID,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Delete an update/announcement (soft delete)."""
    update = await crud.get_update(db=db, update_id=update_id)
    if not update:
        raise NotFoundException(detail=f"Update with ID {update_id} not found")

    entity_data = {"title": update.title, "priority": update.priority.value}
    await crud.delete_update(db=db, update_id=update_id)

    await log_delete(
        db=db,
        entity_type=EntityType.UPDATE,
        entity_id=update_id,
        entity_data=entity_data,
        user=current_user,
        entity_name=update.title,
        request=request,
    )
