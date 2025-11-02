"""
API endpoints for team member management.

Provides full CRUD operations for QA team member profiles.
"""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_active_user, get_db, require_admin_or_lead
from app.crud import team_member as crud
from app.models.audit_log import EntityType
from app.models.user import User
from app.schemas.team_member import (
    TeamMemberCreate,
    TeamMemberReorder,
    TeamMemberResponse,
    TeamMemberUpdate,
)
from app.core.exceptions import NotFoundException
from app.services.audit import log_create, log_delete, log_update

router = APIRouter()


@router.get("/", response_model=List[TeamMemberResponse])
async def get_team_members(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    db: AsyncSession = Depends(get_db),
):
    """
    Get all team members.

    Query Parameters:
    - skip: Number of records to skip (for pagination)
    - limit: Maximum number of records to return
    - active_only: If true, return only active team members (default: true)

    Returns list of team members ordered by display_order.
    """
    team_members = await crud.get_team_members(
        db=db, skip=skip, limit=limit, active_only=active_only
    )
    return team_members


@router.get("/{team_member_id}", response_model=TeamMemberResponse)
async def get_team_member(
    team_member_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """
    Get a specific team member by ID.

    Path Parameters:
    - team_member_id: UUID of the team member

    Returns team member details.
    """
    team_member = await crud.get_team_member(db=db, team_member_id=team_member_id)
    if not team_member:
        raise NotFoundException(detail=f"Team member with ID {team_member_id} not found")
    return team_member


@router.post("/", response_model=TeamMemberResponse, status_code=status.HTTP_201_CREATED)
async def create_team_member(
    team_member_in: TeamMemberCreate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """
    Create a new team member.

    Requires admin or lead role.

    Request Body:
    - full_name: Team member's full name
    - role: Role title (e.g., "QA Lead")
    - bio: Brief biography (optional)
    - email: Contact email (optional)
    - linkedin_url: LinkedIn profile URL (optional)
    - photo_url: Profile photo URL (optional)
    - display_order: Display order (default: 0)
    - is_active: Active status (default: true)

    Returns created team member.
    """
    team_member = await crud.create_team_member(
        db=db,
        team_member_in=team_member_in,
        created_by_id=current_user.id,
    )

    # Log audit trail
    await log_create(
        db=db,
        entity_type=EntityType.TEAM_MEMBER,
        entity_id=team_member.id,
        entity_data=team_member_in.model_dump(),
        user=current_user,
        entity_name=team_member.full_name,
        request=request,
    )

    return team_member


@router.put("/{team_member_id}", response_model=TeamMemberResponse)
async def update_team_member(
    team_member_id: UUID,
    team_member_in: TeamMemberUpdate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """
    Update an existing team member.

    Requires admin or lead role.

    Path Parameters:
    - team_member_id: UUID of the team member to update

    Request Body: (all fields optional)
    - full_name: Team member's full name
    - role: Role title
    - bio: Biography
    - email: Contact email
    - linkedin_url: LinkedIn profile URL
    - photo_url: Profile photo URL
    - display_order: Display order
    - is_active: Active status

    Returns updated team member.
    """
    # Get existing team member
    existing = await crud.get_team_member(db=db, team_member_id=team_member_id)
    if not existing:
        raise NotFoundException(detail=f"Team member with ID {team_member_id} not found")

    # Capture old values for audit
    old_data = {
        "full_name": existing.full_name,
        "role": existing.role,
        "is_active": existing.is_active,
    }

    # Update team member
    updated = await crud.update_team_member(
        db=db,
        team_member_id=team_member_id,
        team_member_in=team_member_in,
    )

    # Capture new values for audit
    new_data = team_member_in.model_dump(exclude_unset=True)

    # Log audit trail
    await log_update(
        db=db,
        entity_type=EntityType.TEAM_MEMBER,
        entity_id=team_member_id,
        old_data=old_data,
        new_data=new_data,
        user=current_user,
        entity_name=updated.full_name,
        request=request,
    )

    return updated


@router.delete("/{team_member_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_team_member(
    team_member_id: UUID,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """
    Delete a team member (soft delete).

    Requires admin or lead role.

    Path Parameters:
    - team_member_id: UUID of the team member to delete

    Sets is_active to false instead of permanently deleting.
    """
    # Get team member for audit trail
    team_member = await crud.get_team_member(db=db, team_member_id=team_member_id)
    if not team_member:
        raise NotFoundException(detail=f"Team member with ID {team_member_id} not found")

    # Capture data for audit
    entity_data = {
        "full_name": team_member.full_name,
        "role": team_member.role,
    }

    # Delete team member
    await crud.delete_team_member(db=db, team_member_id=team_member_id)

    # Log audit trail
    await log_delete(
        db=db,
        entity_type=EntityType.TEAM_MEMBER,
        entity_id=team_member_id,
        entity_data=entity_data,
        user=current_user,
        entity_name=team_member.full_name,
        request=request,
    )


@router.patch("/reorder", response_model=List[TeamMemberResponse])
async def reorder_team_members(
    reorder_data: TeamMemberReorder,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """
    Reorder team members by updating display_order.

    Requires admin or lead role.

    Request Body:
    - team_member_ids: List of team member UUIDs in desired display order

    Returns updated team members.
    """
    # Reorder team members
    updated_members = []
    for index, member_id in enumerate(reorder_data.team_member_ids):
        member = await crud.get_team_member(db=db, team_member_id=member_id)
        if member:
            old_order = member.display_order
            member.display_order = index
            await db.commit()
            await db.refresh(member)
            updated_members.append(member)

            # Log audit trail for each reorder
            await log_update(
                db=db,
                entity_type=EntityType.TEAM_MEMBER,
                entity_id=member_id,
                old_data={"display_order": old_order},
                new_data={"display_order": index},
                user=current_user,
                entity_name=member.full_name,
                request=request,
            )

    return updated_members
