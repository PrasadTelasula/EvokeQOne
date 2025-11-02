"""
CRUD operations for Research model.
"""

import uuid
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.research import Research, ResearchStatus
from app.schemas.research import ResearchCreate, ResearchUpdate


async def create_research(
    db: AsyncSession, research_in: ResearchCreate, created_by_id: uuid.UUID
) -> Research:
    """Create a new research topic."""
    research = Research(
        **research_in.model_dump(),
        created_by_id=created_by_id,
    )
    db.add(research)
    await db.commit()
    await db.refresh(research)
    return research


async def get_research(db: AsyncSession, research_id: uuid.UUID) -> Optional[Research]:
    """Get a research topic by ID."""
    result = await db.execute(select(Research).where(Research.id == research_id))
    return result.scalar_one_or_none()


async def get_research_topics(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    status: Optional[ResearchStatus] = None,
    assigned_to: Optional[uuid.UUID] = None,
) -> List[Research]:
    """Get all research topics."""
    query = select(Research).order_by(Research.display_order, Research.created_at.desc())

    if active_only:
        query = query.where(Research.is_active == True)

    if status:
        query = query.where(Research.status == status)

    if assigned_to:
        query = query.where(Research.assigned_to_id == assigned_to)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def update_research(
    db: AsyncSession, research_id: uuid.UUID, research_in: ResearchUpdate
) -> Optional[Research]:
    """Update a research topic."""
    research = await get_research(db, research_id)
    if not research:
        return None

    update_data = research_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(research, field, value)

    await db.commit()
    await db.refresh(research)
    return research


async def delete_research(db: AsyncSession, research_id: uuid.UUID) -> bool:
    """Delete a research topic (soft delete by setting is_active to False)."""
    research = await get_research(db, research_id)
    if not research:
        return False

    research.is_active = False
    await db.commit()
    return True


async def hard_delete_research(db: AsyncSession, research_id: uuid.UUID) -> bool:
    """Permanently delete a research topic."""
    research = await get_research(db, research_id)
    if not research:
        return False

    await db.delete(research)
    await db.commit()
    return True
