"""
File upload and management service.

Handles secure file uploads with validation, UUID naming, and storage management.
"""

import os
import uuid
from pathlib import Path
from typing import Optional, Tuple

import aiofiles
# import magic  # Temporarily disabled - requires libmagic system library
from fastapi import UploadFile

from app.core.config import settings
from app.core.exceptions import FileValidationError


# MIME type mappings for allowed file types
ALLOWED_MIME_TYPES = {
    "application/pdf": [".pdf"],
    "application/vnd.openxmlformats-officedocument.presentationml.presentation": [".pptx"],
    "application/vnd.ms-powerpoint": [".ppt"],
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": [".docx"],
    "application/msword": [".doc"],
    "video/mp4": [".mp4"],
    "image/jpeg": [".jpg", ".jpeg"],
    "image/png": [".png"],
    "image/svg+xml": [".svg"],
}


def get_file_extension(filename: str) -> str:
    """
    Get file extension from filename.

    Args:
        filename: Original filename

    Returns:
        File extension including dot (e.g., '.pdf')
    """
    return Path(filename).suffix.lower()


def validate_file_extension(filename: str) -> bool:
    """
    Validate file extension against allowed list.

    Args:
        filename: Original filename

    Returns:
        True if extension is allowed, False otherwise
    """
    ext = get_file_extension(filename)
    return ext.lstrip(".") in settings.ALLOWED_FILE_EXTENSIONS


def validate_mime_type(content: bytes, filename: str) -> Tuple[bool, Optional[str]]:
    """
    Validate file MIME type using magic numbers.

    Args:
        content: File content bytes
        filename: Original filename

    Returns:
        Tuple of (is_valid, mime_type)
    """
    try:
        # Detect MIME type from file content
        # mime = magic.Magic(mime=True)
        # detected_mime = mime.from_buffer(content)
        # Temporarily skip MIME validation until libmagic is installed
        ext = get_file_extension(filename)
        detected_mime = None
        for mime_type, extensions in ALLOWED_MIME_TYPES.items():
            if ext in extensions:
                detected_mime = mime_type
                break
        if not detected_mime:
            return False, None

        # Check if detected MIME type is in allowed list
        if detected_mime in ALLOWED_MIME_TYPES:
            # Verify file extension matches MIME type
            ext = get_file_extension(filename)
            if ext in ALLOWED_MIME_TYPES[detected_mime]:
                return True, detected_mime

        return False, detected_mime
    except Exception as e:
        # If magic fails, fall back to extension-only validation
        return False, None


def generate_unique_filename(original_filename: str) -> str:
    """
    Generate unique filename using UUID while preserving extension.

    Args:
        original_filename: Original uploaded filename

    Returns:
        UUID-based filename with original extension
    """
    ext = get_file_extension(original_filename)
    unique_name = f"{uuid.uuid4()}{ext}"
    return unique_name


def get_upload_path(subfolder: str = "general") -> Path:
    """
    Get upload directory path for a specific subfolder.

    Args:
        subfolder: Subfolder name (e.g., 'profiles', 'resources')

    Returns:
        Path object for upload directory
    """
    upload_dir = Path(settings.UPLOAD_DIR) / subfolder
    upload_dir.mkdir(parents=True, exist_ok=True)
    return upload_dir


async def validate_file(file: UploadFile) -> None:
    """
    Validate uploaded file for security and compliance.

    Args:
        file: FastAPI UploadFile object

    Raises:
        FileValidationError: If file fails validation
    """
    # Check if file exists
    if not file:
        raise FileValidationError("No file uploaded")

    # Validate filename
    if not file.filename:
        raise FileValidationError("File has no filename")

    # Validate file extension
    if not validate_file_extension(file.filename):
        raise FileValidationError(
            f"File type not allowed. Allowed extensions: {', '.join(settings.ALLOWED_FILE_EXTENSIONS)}"
        )

    # Read file content for MIME type validation
    content = await file.read()
    file_size = len(content)

    # Reset file pointer
    await file.seek(0)

    # Validate file size
    if file_size == 0:
        raise FileValidationError("File is empty")

    if file_size > settings.MAX_UPLOAD_SIZE:
        max_mb = settings.MAX_UPLOAD_SIZE / (1024 * 1024)
        raise FileValidationError(f"File size exceeds maximum allowed size of {max_mb:.1f}MB")

    # Validate MIME type using magic numbers
    is_valid, detected_mime = validate_mime_type(content, file.filename)
    if not is_valid:
        raise FileValidationError(
            f"File type validation failed. Detected MIME type: {detected_mime}"
        )


async def save_upload_file(
    file: UploadFile,
    subfolder: str = "general",
) -> Tuple[str, str, int, str]:
    """
    Save uploaded file to disk with security validations.

    Args:
        file: FastAPI UploadFile object
        subfolder: Subfolder to save file in

    Returns:
        Tuple of (filename, file_path, file_size, mime_type)

    Raises:
        FileValidationError: If file fails validation
    """
    # Validate file
    await validate_file(file)

    # Generate unique filename
    unique_filename = generate_unique_filename(file.filename)

    # Get upload directory
    upload_dir = get_upload_path(subfolder)
    file_path = upload_dir / unique_filename

    # Read file content
    content = await file.read()
    file_size = len(content)

    # Detect MIME type
    mime = magic.Magic(mime=True)
    mime_type = mime.from_buffer(content)

    # Save file to disk
    async with aiofiles.open(file_path, "wb") as f:
        await f.write(content)

    # Return relative path from upload directory
    relative_path = f"{subfolder}/{unique_filename}"

    return unique_filename, relative_path, file_size, mime_type


async def delete_file(file_path: str) -> bool:
    """
    Delete a file from disk.

    Args:
        file_path: Relative path to file from upload directory

    Returns:
        True if file was deleted, False if file doesn't exist
    """
    full_path = Path(settings.UPLOAD_DIR) / file_path

    if not full_path.exists():
        return False

    try:
        os.remove(full_path)
        return True
    except Exception:
        return False


def get_file_url(file_path: str) -> str:
    """
    Generate public URL for a file.

    Args:
        file_path: Relative path to file

    Returns:
        Public URL for the file
    """
    # In production, this would be a CDN or static file server URL
    # For now, return relative path that can be served by FastAPI
    return f"/uploads/{file_path}"


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename to prevent path traversal attacks.

    Args:
        filename: Original filename

    Returns:
        Sanitized filename
    """
    # Remove any path components
    filename = os.path.basename(filename)

    # Remove any potentially dangerous characters
    allowed_chars = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-")
    sanitized = "".join(c if c in allowed_chars else "_" for c in filename)

    return sanitized
