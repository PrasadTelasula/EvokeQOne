"""
CRUD operations for Resource model.
"""

import uuid
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.resource import Resource, ResourceType
from app.schemas.resource import ResourceCreate, ResourceUpdate


async def create_resource(
    db: AsyncSession, resource_in: ResourceCreate, created_by_id: uuid.UUID
) -> Resource:
    """Create a new resource."""
    resource = Resource(
        **resource_in.model_dump(),
        created_by_id=created_by_id,
    )
    db.add(resource)
    await db.commit()
    await db.refresh(resource)
    return resource


async def get_resource(db: AsyncSession, resource_id: uuid.UUID) -> Optional[Resource]:
    """Get a resource by ID."""
    result = await db.execute(select(Resource).where(Resource.id == resource_id))
    return result.scalar_one_or_none()


async def get_resources(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    resource_type: Optional[ResourceType] = None,
    featured_only: bool = False,
) -> List[Resource]:
    """Get all resources."""
    query = select(Resource).order_by(Resource.display_order, Resource.title)

    if active_only:
        query = query.where(Resource.is_active == True)

    if resource_type:
        query = query.where(Resource.resource_type == resource_type)

    if featured_only:
        query = query.where(Resource.is_featured == True)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


async def update_resource(
    db: AsyncSession, resource_id: uuid.UUID, resource_in: ResourceUpdate
) -> Optional[Resource]:
    """Update a resource."""
    resource = await get_resource(db, resource_id)
    if not resource:
        return None

    update_data = resource_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(resource, field, value)

    await db.commit()
    await db.refresh(resource)
    return resource


async def delete_resource(db: AsyncSession, resource_id: uuid.UUID) -> bool:
    """Delete a resource (soft delete by setting is_active to False)."""
    resource = await get_resource(db, resource_id)
    if not resource:
        return False

    resource.is_active = False
    await db.commit()
    return True


async def hard_delete_resource(db: AsyncSession, resource_id: uuid.UUID) -> bool:
    """Permanently delete a resource."""
    resource = await get_resource(db, resource_id)
    if not resource:
        return False

    await db.delete(resource)
    await db.commit()
    return True
