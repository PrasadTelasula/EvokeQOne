"""
API endpoints for QA tools management.
"""

from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_active_user, get_db, require_admin_or_lead
from app.crud import tool as crud
from app.models.audit_log import EntityType
from app.models.tool import ToolCategory
from app.models.user import User
from app.schemas.tool import ToolCreate, ToolResponse, ToolUpdate
from app.core.exceptions import NotFoundException
from app.services.audit import log_create, log_delete, log_update

router = APIRouter()


@router.get("/", response_model=List[ToolResponse])
async def get_tools(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    category: Optional[ToolCategory] = None,
    featured_only: bool = False,
    db: AsyncSession = Depends(get_db),
):
    """Get all tools with optional filtering by category and featured status."""
    tools = await crud.get_tools(
        db=db,
        skip=skip,
        limit=limit,
        active_only=active_only,
        category=category,
        featured_only=featured_only,
    )
    return tools


@router.get("/{tool_id}", response_model=ToolResponse)
async def get_tool(
    tool_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """Get a specific tool by ID."""
    tool = await crud.get_tool(db=db, tool_id=tool_id)
    if not tool:
        raise NotFoundException(detail=f"Tool with ID {tool_id} not found")
    return tool


@router.post("/", response_model=ToolResponse, status_code=status.HTTP_201_CREATED)
async def create_tool(
    tool_in: ToolCreate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Create a new tool."""
    tool = await crud.create_tool(
        db=db,
        tool_in=tool_in,
        created_by_id=current_user.id,
    )

    await log_create(
        db=db,
        entity_type=EntityType.TOOL,
        entity_id=tool.id,
        entity_data=tool_in.model_dump(),
        user=current_user,
        entity_name=tool.name,
        request=request,
    )

    return tool


@router.put("/{tool_id}", response_model=ToolResponse)
async def update_tool(
    tool_id: UUID,
    tool_in: ToolUpdate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Update an existing tool."""
    existing = await crud.get_tool(db=db, tool_id=tool_id)
    if not existing:
        raise NotFoundException(detail=f"Tool with ID {tool_id} not found")

    old_data = {"name": existing.name, "category": existing.category.value}
    updated = await crud.update_tool(db=db, tool_id=tool_id, tool_in=tool_in)
    new_data = tool_in.model_dump(exclude_unset=True)

    await log_update(
        db=db,
        entity_type=EntityType.TOOL,
        entity_id=tool_id,
        old_data=old_data,
        new_data=new_data,
        user=current_user,
        entity_name=updated.name,
        request=request,
    )

    return updated


@router.delete("/{tool_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_tool(
    tool_id: UUID,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Delete a tool (soft delete)."""
    tool = await crud.get_tool(db=db, tool_id=tool_id)
    if not tool:
        raise NotFoundException(detail=f"Tool with ID {tool_id} not found")

    entity_data = {"name": tool.name, "category": tool.category.value}
    await crud.delete_tool(db=db, tool_id=tool_id)

    await log_delete(
        db=db,
        entity_type=EntityType.TOOL,
        entity_id=tool_id,
        entity_data=entity_data,
        user=current_user,
        entity_name=tool.name,
        request=request,
    )
