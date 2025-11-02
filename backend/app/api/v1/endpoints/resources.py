"""
API endpoints for training resources management.
"""

from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, File, Request, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_active_user, get_db, require_admin_or_lead
from app.crud import resource as crud
from app.models.audit_log import EntityType
from app.models.resource import ResourceType
from app.models.user import User
from app.schemas.resource import ResourceCreate, ResourceResponse, ResourceUpdate
from app.core.exceptions import NotFoundException
from app.services.audit import log_create, log_delete, log_file_upload, log_update
from app.services.file import save_upload_file, get_file_url

router = APIRouter()


@router.get("/", response_model=List[ResourceResponse])
async def get_resources(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    resource_type: Optional[ResourceType] = None,
    featured_only: bool = False,
    db: AsyncSession = Depends(get_db),
):
    """Get all resources with optional filtering."""
    resources = await crud.get_resources(
        db=db,
        skip=skip,
        limit=limit,
        active_only=active_only,
        resource_type=resource_type,
        featured_only=featured_only,
    )
    return resources


@router.get("/{resource_id}", response_model=ResourceResponse)
async def get_resource(
    resource_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    """Get a specific resource by ID."""
    resource = await crud.get_resource(db=db, resource_id=resource_id)
    if not resource:
        raise NotFoundException(detail=f"Resource with ID {resource_id} not found")
    return resource


@router.post("/", response_model=ResourceResponse, status_code=status.HTTP_201_CREATED)
async def create_resource(
    resource_in: ResourceCreate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Create a new resource."""
    resource = await crud.create_resource(
        db=db,
        resource_in=resource_in,
        created_by_id=current_user.id,
    )

    await log_create(
        db=db,
        entity_type=EntityType.RESOURCE,
        entity_id=resource.id,
        entity_data=resource_in.model_dump(),
        user=current_user,
        entity_name=resource.title,
        request=request,
    )

    return resource


@router.post("/upload", response_model=dict, status_code=status.HTTP_201_CREATED)
async def upload_resource_file(
    file: UploadFile = File(...),
    request: Request = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """
    Upload a file for a resource.

    Accepts: PDF, PPTX, DOCX, MP4, JPG, PNG, SVG
    Max size: 50MB

    Returns file information including URL.
    """
    # Save file to storage
    filename, file_path, file_size, mime_type = await save_upload_file(
        file=file,
        subfolder="resources",
    )

    # Generate public URL
    file_url = get_file_url(file_path)

    # Log file upload
    await log_file_upload(
        db=db,
        user=current_user,
        filename=filename,
        file_size=file_size,
        mime_type=mime_type,
        entity_type=EntityType.RESOURCE,
        request=request,
    )

    return {
        "filename": filename,
        "file_url": file_url,
        "file_path": file_path,
        "file_size": file_size,
        "mime_type": mime_type,
    }


@router.put("/{resource_id}", response_model=ResourceResponse)
async def update_resource(
    resource_id: UUID,
    resource_in: ResourceUpdate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Update an existing resource."""
    existing = await crud.get_resource(db=db, resource_id=resource_id)
    if not existing:
        raise NotFoundException(detail=f"Resource with ID {resource_id} not found")

    old_data = {"title": existing.title, "resource_type": existing.resource_type.value}
    updated = await crud.update_resource(db=db, resource_id=resource_id, resource_in=resource_in)
    new_data = resource_in.model_dump(exclude_unset=True)

    await log_update(
        db=db,
        entity_type=EntityType.RESOURCE,
        entity_id=resource_id,
        old_data=old_data,
        new_data=new_data,
        user=current_user,
        entity_name=updated.title,
        request=request,
    )

    return updated


@router.delete("/{resource_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_resource(
    resource_id: UUID,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """Delete a resource (soft delete)."""
    resource = await crud.get_resource(db=db, resource_id=resource_id)
    if not resource:
        raise NotFoundException(detail=f"Resource with ID {resource_id} not found")

    entity_data = {"title": resource.title, "resource_type": resource.resource_type.value}
    await crud.delete_resource(db=db, resource_id=resource_id)

    await log_delete(
        db=db,
        entity_type=EntityType.RESOURCE,
        entity_id=resource_id,
        entity_data=entity_data,
        user=current_user,
        entity_name=resource.title,
        request=request,
    )
