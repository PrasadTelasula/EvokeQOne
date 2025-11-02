"""
CRUD operations for TeamMember model.
"""

import uuid
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.team_member import TeamMember
from app.schemas.team_member import TeamMemberCreate, TeamMemberUpdate


async def create_team_member(
    db: AsyncSession, team_member_in: TeamMemberCreate, created_by_id: uuid.UUID
) -> TeamMember:
    """Create a new team member."""
    team_member = TeamMember(
        **team_member_in.model_dump(),
        created_by_id=created_by_id,
    )
    db.add(team_member)
    await db.commit()
    await db.refresh(team_member)
    return team_member


async def get_team_member(db: AsyncSession, team_member_id: uuid.UUID) -> Optional[TeamMember]:
    """Get a team member by ID."""
    result = await db.execute(select(TeamMember).where(TeamMember.id == team_member_id))
    return result.scalar_one_or_none()


async def get_team_members(
    db: AsyncSession, skip: int = 0, limit: int = 100, active_only: bool = True
) -> List[TeamMember]:
    """Get all team members."""
    query = select(TeamMember).order_by(TeamMember.display_order, TeamMember.full_name)

    if active_only:
        query = query.where(TeamMember.is_active == True)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def update_team_member(
    db: AsyncSession, team_member_id: uuid.UUID, team_member_in: TeamMemberUpdate
) -> Optional[TeamMember]:
    """Update a team member."""
    team_member = await get_team_member(db, team_member_id)
    if not team_member:
        return None

    update_data = team_member_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(team_member, field, value)

    await db.commit()
    await db.refresh(team_member)
    return team_member


async def delete_team_member(db: AsyncSession, team_member_id: uuid.UUID) -> bool:
    """Delete a team member (soft delete by setting is_active to False)."""
    team_member = await get_team_member(db, team_member_id)
    if not team_member:
        return False

    team_member.is_active = False
    await db.commit()
    return True


async def hard_delete_team_member(db: AsyncSession, team_member_id: uuid.UUID) -> bool:
    """Permanently delete a team member."""
    team_member = await get_team_member(db, team_member_id)
    if not team_member:
        return False

    await db.delete(team_member)
    await db.commit()
    return True
