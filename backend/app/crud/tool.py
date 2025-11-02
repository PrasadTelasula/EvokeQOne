"""
CRUD operations for Tool model.
"""

import uuid
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.tool import Tool, ToolCategory
from app.schemas.tool import ToolCreate, ToolUpdate


async def create_tool(
    db: AsyncSession, tool_in: ToolCreate, created_by_id: uuid.UUID
) -> Tool:
    """Create a new tool."""
    tool = Tool(
        **tool_in.model_dump(),
        created_by_id=created_by_id,
    )
    db.add(tool)
    await db.commit()
    await db.refresh(tool)
    return tool


async def get_tool(db: AsyncSession, tool_id: uuid.UUID) -> Optional[Tool]:
    """Get a tool by ID."""
    result = await db.execute(select(Tool).where(Tool.id == tool_id))
    return result.scalar_one_or_none()


async def get_tools(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    category: Optional[ToolCategory] = None,
    featured_only: bool = False,
) -> List[Tool]:
    """Get all tools."""
    query = select(Tool).order_by(Tool.display_order, Tool.name)

    if active_only:
        query = query.where(Tool.is_active == True)

    if category:
        query = query.where(Tool.category == category)

    if featured_only:
        query = query.where(Tool.is_featured == True)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def update_tool(
    db: AsyncSession, tool_id: uuid.UUID, tool_in: ToolUpdate
) -> Optional[Tool]:
    """Update a tool."""
    tool = await get_tool(db, tool_id)
    if not tool:
        return None

    update_data = tool_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(tool, field, value)

    await db.commit()
    await db.refresh(tool)
    return tool


async def delete_tool(db: AsyncSession, tool_id: uuid.UUID) -> bool:
    """Delete a tool (soft delete by setting is_active to False)."""
    tool = await get_tool(db, tool_id)
    if not tool:
        return False

    tool.is_active = False
    await db.commit()
    return True


async def hard_delete_tool(db: AsyncSession, tool_id: uuid.UUID) -> bool:
    """Permanently delete a tool."""
    tool = await get_tool(db, tool_id)
    if not tool:
        return False

    await db.delete(tool)
    await db.commit()
    return True
