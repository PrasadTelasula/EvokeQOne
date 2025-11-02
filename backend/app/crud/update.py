"""
CRUD operations for Update model.
"""

import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.update import Update, UpdatePriority
from app.schemas.update import UpdateCreate, UpdateUpdate


async def create_update(
    db: AsyncSession, update_in: UpdateCreate, created_by_id: uuid.UUID
) -> Update:
    """Create a new update/announcement."""
    update = Update(
        **update_in.model_dump(),
        created_by_id=created_by_id,
    )
    db.add(update)
    await db.commit()
    await db.refresh(update)
    return update


async def get_update(db: AsyncSession, update_id: uuid.UUID) -> Optional[Update]:
    """Get an update by ID."""
    result = await db.execute(select(Update).where(Update.id == update_id))
    return result.scalar_one_or_none()


async def get_updates(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    priority: Optional[UpdatePriority] = None,
) -> List[Update]:
    """Get all updates."""
    query = select(Update).order_by(
        Update.display_order, Update.published_date.desc()
    )

    if active_only:
        query = query.where(Update.is_active == True)

    if priority:
        query = query.where(Update.priority == priority)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def update_update(
    db: AsyncSession, update_id: uuid.UUID, update_in: UpdateUpdate
) -> Optional[Update]:
    """Update an announcement."""
    update = await get_update(db, update_id)
    if not update:
        return None

    update_data = update_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(update, field, value)

    await db.commit()
    await db.refresh(update)
    return update


async def delete_update(db: AsyncSession, update_id: uuid.UUID) -> bool:
    """Delete an update (soft delete by setting is_active to False)."""
    update = await get_update(db, update_id)
    if not update:
        return False

    update.is_active = False
    await db.commit()
    return True


async def hard_delete_update(db: AsyncSession, update_id: uuid.UUID) -> bool:
    """Permanently delete an update."""
    update = await get_update(db, update_id)
    if not update:
        return False

    await db.delete(update)
    await db.commit()
    return True
