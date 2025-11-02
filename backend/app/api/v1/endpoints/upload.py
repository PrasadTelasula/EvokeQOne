"""
API endpoints for file uploads.

Centralized file upload handling with security validation.
"""

from fastapi import APIRouter, Depends, File, Request, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, require_admin_or_lead
from app.models.audit_log import EntityType
from app.models.user import User
from app.services.audit import log_file_upload
from app.services.file import save_upload_file, get_file_url

router = APIRouter()


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def upload_file(
    file: UploadFile = File(...),
    subfolder: str = "general",
    request: Request = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """
    Upload a file with security validation.

    Supported file types:
    - Documents: PDF, PPTX, DOCX
    - Images: JPG, PNG, SVG
    - Videos: MP4

    Maximum file size: 50MB

    Query Parameters:
    - subfolder: Subfolder to store file in (default: 'general')
      Options: 'profiles', 'tools', 'resources', 'general'

    Returns file information including:
    - filename: Generated UUID filename
    - file_url: Public URL for the file
    - file_path: Relative path from upload directory
    - file_size: Size in bytes
    - mime_type: Detected MIME type
    """
    # Save file to storage
    filename, file_path, file_size, mime_type = await save_upload_file(
        file=file,
        subfolder=subfolder,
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
        entity_type=EntityType.SYSTEM,
        request=request,
    )

    return {
        "success": True,
        "filename": filename,
        "file_url": file_url,
        "file_path": file_path,
        "file_size": file_size,
        "mime_type": mime_type,
    }


@router.post("/profile", response_model=dict, status_code=status.HTTP_201_CREATED)
async def upload_profile_photo(
    file: UploadFile = File(...),
    request: Request = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """
    Upload a profile photo for team members.

    Supported file types: JPG, PNG
    Maximum file size: 5MB (enforced in file validation)

    Returns file information.
    """
    # Save file to profiles subfolder
    filename, file_path, file_size, mime_type = await save_upload_file(
        file=file,
        subfolder="profiles",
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
        entity_type=EntityType.TEAM_MEMBER,
        request=request,
    )

    return {
        "success": True,
        "filename": filename,
        "file_url": file_url,
        "file_path": file_path,
        "file_size": file_size,
        "mime_type": mime_type,
    }


@router.post("/tool-icon", response_model=dict, status_code=status.HTTP_201_CREATED)
async def upload_tool_icon(
    file: UploadFile = File(...),
    request: Request = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_or_lead),
):
    """
    Upload an icon for a tool.

    Supported file types: SVG, PNG
    Maximum file size: 1MB

    Returns file information.
    """
    # Save file to tools subfolder
    filename, file_path, file_size, mime_type = await save_upload_file(
        file=file,
        subfolder="tools",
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
        entity_type=EntityType.TOOL,
        request=request,
    )

    return {
        "success": True,
        "filename": filename,
        "file_url": file_url,
        "file_path": file_path,
        "file_size": file_size,
        "mime_type": mime_type,
    }
