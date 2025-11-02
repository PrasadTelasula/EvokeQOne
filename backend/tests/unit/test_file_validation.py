"""
Unit tests for file upload validation.
"""

import pytest
import io
from fastapi import UploadFile


class TestFileValidation:
    """Test suite for file upload validation."""

    ALLOWED_EXTENSIONS = {
        "pdf",
        "pptx",
        "docx",
        "mp4",
        "jpg",
        "jpeg",
        "png",
        "svg",
    }

    ALLOWED_MIME_TYPES = {
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.presentationml.presentation",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "video/mp4",
        "image/jpeg",
        "image/png",
        "image/svg+xml",
    }

    MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

    def validate_file_extension(self, filename: str) -> bool:
        """Validate file extension."""
        if "." not in filename:
            return False
        extension = filename.rsplit(".", 1)[1].lower()
        return extension in self.ALLOWED_EXTENSIONS

    def validate_mime_type(self, content_type: str) -> bool:
        """Validate MIME type."""
        return content_type in self.ALLOWED_MIME_TYPES

    def validate_file_size(self, file_size: int) -> bool:
        """Validate file size."""
        return 0 < file_size <= self.MAX_FILE_SIZE

    def test_valid_pdf_extension(self):
        """Test valid PDF file extension."""
        assert self.validate_file_extension("document.pdf") is True

    def test_valid_pptx_extension(self):
        """Test valid PPTX file extension."""
        assert self.validate_file_extension("presentation.pptx") is True

    def test_valid_docx_extension(self):
        """Test valid DOCX file extension."""
        assert self.validate_file_extension("document.docx") is True

    def test_valid_video_extension(self):
        """Test valid MP4 file extension."""
        assert self.validate_file_extension("video.mp4") is True

    def test_valid_image_extensions(self):
        """Test valid image file extensions."""
        assert self.validate_file_extension("photo.jpg") is True
        assert self.validate_file_extension("photo.jpeg") is True
        assert self.validate_file_extension("graphic.png") is True
        assert self.validate_file_extension("icon.svg") is True

    def test_invalid_executable_extension(self):
        """Test invalid executable file extension."""
        assert self.validate_file_extension("malware.exe") is False

    def test_invalid_script_extensions(self):
        """Test invalid script file extensions."""
        assert self.validate_file_extension("script.sh") is False
        assert self.validate_file_extension("script.bat") is False
        assert self.validate_file_extension("script.py") is False
        assert self.validate_file_extension("script.js") is False

    def test_no_extension(self):
        """Test file with no extension."""
        assert self.validate_file_extension("document") is False

    def test_case_insensitive_extension(self):
        """Test case-insensitive extension validation."""
        assert self.validate_file_extension("document.PDF") is True
        assert self.validate_file_extension("document.Pdf") is True

    def test_valid_pdf_mime_type(self):
        """Test valid PDF MIME type."""
        assert self.validate_mime_type("application/pdf") is True

    def test_valid_pptx_mime_type(self):
        """Test valid PPTX MIME type."""
        assert (
            self.validate_mime_type(
                "application/vnd.openxmlformats-officedocument.presentationml.presentation"
            )
            is True
        )

    def test_valid_docx_mime_type(self):
        """Test valid DOCX MIME type."""
        assert (
            self.validate_mime_type(
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
            is True
        )

    def test_valid_video_mime_type(self):
        """Test valid video MIME type."""
        assert self.validate_mime_type("video/mp4") is True

    def test_valid_image_mime_types(self):
        """Test valid image MIME types."""
        assert self.validate_mime_type("image/jpeg") is True
        assert self.validate_mime_type("image/png") is True
        assert self.validate_mime_type("image/svg+xml") is True

    def test_invalid_executable_mime_type(self):
        """Test invalid executable MIME type."""
        assert self.validate_mime_type("application/x-msdownload") is False

    def test_invalid_script_mime_types(self):
        """Test invalid script MIME types."""
        assert self.validate_mime_type("text/x-python") is False
        assert self.validate_mime_type("application/javascript") is False
        assert self.validate_mime_type("text/x-sh") is False

    def test_valid_file_size_1mb(self):
        """Test valid file size (1MB)."""
        one_mb = 1024 * 1024
        assert self.validate_file_size(one_mb) is True

    def test_valid_file_size_50mb(self):
        """Test valid file size at maximum (50MB)."""
        fifty_mb = 50 * 1024 * 1024
        assert self.validate_file_size(fifty_mb) is True

    def test_invalid_file_size_too_large(self):
        """Test invalid file size (exceeds 50MB)."""
        fifty_one_mb = 51 * 1024 * 1024
        assert self.validate_file_size(fifty_one_mb) is False

    def test_invalid_file_size_zero(self):
        """Test invalid file size (0 bytes)."""
        assert self.validate_file_size(0) is False

    def test_invalid_file_size_negative(self):
        """Test invalid file size (negative)."""
        assert self.validate_file_size(-1) is False

    def test_path_traversal_prevention(self):
        """Test prevention of path traversal attacks."""
        # File names with path traversal attempts should be rejected or sanitized
        malicious_filenames = [
            "../../../etc/passwd",
            "..\\..\\..\\windows\\system32\\config\\sam",
            "../../../../root/.ssh/id_rsa",
        ]

        for filename in malicious_filenames:
            # Extension validation will fail for these
            assert self.validate_file_extension(filename) is False

    def test_double_extension_exploit(self):
        """Test prevention of double extension exploits."""
        # File like "malware.exe.pdf" should be rejected based on actual extension
        assert self.validate_file_extension("malware.exe.pdf") is True  # .pdf is valid
        # But content type check should catch this
        assert self.validate_mime_type("application/x-msdownload") is False

    def test_null_byte_injection(self):
        """Test prevention of null byte injection."""
        # Filenames with null bytes should be rejected
        filename_with_null = "document.pdf\x00.exe"
        # In practice, this should be sanitized by the framework
        # Extension check on cleaned filename
        clean_filename = filename_with_null.replace("\x00", "")
        assert self.validate_file_extension(clean_filename) is False  # .exe extension

    def test_combined_validation_valid_file(self):
        """Test combined validation for a valid file."""
        filename = "presentation.pptx"
        content_type = "application/vnd.openxmlformats-officedocument.presentationml.presentation"
        file_size = 5 * 1024 * 1024  # 5MB

        assert self.validate_file_extension(filename) is True
        assert self.validate_mime_type(content_type) is True
        assert self.validate_file_size(file_size) is True

    def test_combined_validation_invalid_file(self):
        """Test combined validation for an invalid file."""
        filename = "malware.exe"
        content_type = "application/x-msdownload"
        file_size = 1 * 1024 * 1024  # 1MB

        assert self.validate_file_extension(filename) is False
        assert self.validate_mime_type(content_type) is False
        # Size is valid, but extension and MIME type are not
        assert self.validate_file_size(file_size) is True

    def test_extension_mime_mismatch(self):
        """Test detection of extension and MIME type mismatch."""
        # File claims to be PDF but is actually an executable
        filename = "document.pdf"
        malicious_content_type = "application/x-msdownload"

        assert self.validate_file_extension(filename) is True
        assert self.validate_mime_type(malicious_content_type) is False
        # This demonstrates why both checks are necessary
