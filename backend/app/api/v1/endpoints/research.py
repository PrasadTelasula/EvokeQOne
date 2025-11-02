"""
API endpoints for research topics management.
"""

from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_active_user, get_db, require_admin_or_lead
from app.crud import research as crud
from app.models.audit_log import EntityType
from app.models.research import ResearchStatus
from app.models.user import User
from app.schemas.research import ResearchCreate, ResearchResponse, ResearchUpdate
from app.core.exceptions import NotFoundException
from app.services.audit import log_create, log_delete, log_update

router = APIRouter()


@router.get("/", response_model=List[ResearchResponse])
async def get_research_topics(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    status: Optional[ResearchStatus] = None,
    assigned_to: Optional[UUID] = None,
    db: AsyncSession = Depends(get_db),
):
    """Get all research topics with optional filtering."""
    research_topics = await crud.get_research_topics(
        db=db,
        skip=skip,
        limit=limit,
        active_only=active_only,
        status=status,
        assigned_to=assigned_to,
    )
    return research_topics


@router.get("/{research_id}", response_model=ResearchResponse)
async def get_research(
    research_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """Get a specific research topic by ID."""
    research = await crud.get_research(db=db, research_id=research_id)
    if not research:
        raise NotFoundException(detail=f"Research topic with ID {research_id} not found")
    return research


@router.post("/", response_model=ResearchResponse, status_code=status.HTTP_201_CREATED)
async def create_research(
    research_in: ResearchCreate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Create a new research topic."""
    research = await crud.create_research(
        db=db,
        research_in=research_in,
        created_by_id=current_user.id,
    )

    await log_create(
        db=db,
        entity_type=EntityType.RESEARCH,
        entity_id=research.id,
        entity_data=research_in.model_dump(),
        user=current_user,
        entity_name=research.title,
        request=request,
    )

    return research


@router.put("/{research_id}", response_model=ResearchResponse)
async def update_research(
    research_id: UUID,
    research_in: ResearchUpdate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Update an existing research topic."""
    existing = await crud.get_research(db=db, research_id=research_id)
    if not existing:
        raise NotFoundException(detail=f"Research topic with ID {research_id} not found")

    old_data = {"title": existing.title, "status": existing.status.value}
    updated = await crud.update_research(db=db, research_id=research_id, research_in=research_in)
    new_data = research_in.model_dump(exclude_unset=True)

    await log_update(
        db=db,
        entity_type=EntityType.RESEARCH,
        entity_id=research_id,
        old_data=old_data,
        new_data=new_data,
        user=current_user,
        entity_name=updated.title,
        request=request,
    )

    return updated


@router.delete("/{research_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_research(
    research_id: UUID,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Delete a research topic (soft delete)."""
    research = await crud.get_research(db=db, research_id=research_id)
    if not research:
        raise NotFoundException(detail=f"Research topic with ID {research_id} not found")

    entity_data = {"title": research.title, "status": research.status.value}
    await crud.delete_research(db=db, research_id=research_id)

    await log_delete(
        db=db,
        entity_type=EntityType.RESEARCH,
        entity_id=research_id,
        entity_data=entity_data,
        user=current_user,
        entity_name=research.title,
        request=request,
    )
