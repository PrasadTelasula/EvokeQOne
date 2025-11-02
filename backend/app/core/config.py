"""
Application configuration using Pydantic settings.

All environment variables are loaded from .env file and validated.
"""

import json
from typing import Annotated, Any

from pydantic import (
    AnyHttpUrl,
    BeforeValidator,
    computed_field,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict


def parse_cors(v: Any) -> list[str] | str:
    """Parse CORS origins from string or list."""
    if isinstance(v, str):
        # Try to parse as JSON array first
        if v.startswith("["):
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                pass
        # Fall back to comma-separated values
        return [i.strip() for i in v.split(",")]
    elif isinstance(v, list):
        return v
    raise ValueError(v)


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore",
    )

    # Application
    PROJECT_NAME: str = "QA Team Portal"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = "development"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str

    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Password policy
    PASSWORD_MIN_LENGTH: int = 8
    PASSWORD_REQUIRE_UPPERCASE: bool = True
    PASSWORD_REQUIRE_LOWERCASE: bool = True
    PASSWORD_REQUIRE_DIGIT: bool = True
    PASSWORD_REQUIRE_SPECIAL: bool = True

    # Account lockout
    MAX_FAILED_LOGIN_ATTEMPTS: int = 5
    ACCOUNT_LOCKOUT_DURATION_MINUTES: int = 30

    # Session timeout
    SESSION_TIMEOUT_MINUTES: int = 30

    # CORS
    ALLOWED_ORIGINS: Annotated[list[str], BeforeValidator(parse_cors)] = []

    # File Upload
    MAX_UPLOAD_SIZE: int = 52428800  # 50MB in bytes
    UPLOAD_DIR: str = "./storage/uploads"
    ALLOWED_FILE_EXTENSIONS: list[str] = [
        "pdf",
        "pptx",
        "docx",
        "mp4",
        "jpg",
        "jpeg",
        "png",
        "svg",
    ]

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "./storage/logs/app.log"
    LOG_MAX_BYTES: int = 10485760  # 10MB
    LOG_BACKUP_COUNT: int = 5

    # Rate limiting
    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_AUTH_REQUESTS: int = 5
    RATE_LIMIT_AUTH_WINDOW_SECONDS: int = 300  # 5 minutes

    # Admin user (for initial setup)
    FIRST_SUPERUSER_EMAIL: str = "admin@example.com"
    FIRST_SUPERUSER_PASSWORD: str = "changeme"

    @computed_field  # type: ignore[misc]
    @property
    def server_host(self) -> str:
        """Generate server host URL based on environment."""
        if self.ENVIRONMENT == "production":
            return "https://qa-portal.evoke.com"
        return "http://localhost:8000"

    @model_validator(mode="after")
    def validate_settings(self) -> "Settings":
        """Validate critical settings."""
        # Ensure secret key is set and strong
        if not self.SECRET_KEY or len(self.SECRET_KEY) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters long")

        # Ensure production environment has proper configuration
        if self.ENVIRONMENT == "production":
            if self.DEBUG:
                raise ValueError("DEBUG must be False in production")
            if "localhost" in str(self.ALLOWED_ORIGINS):
                raise ValueError("ALLOWED_ORIGINS cannot contain localhost in production")

        return self


# Global settings instance
settings = Settings()
