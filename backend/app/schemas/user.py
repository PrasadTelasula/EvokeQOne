"""
Pydantic schemas for User CRUD operations.
"""
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, validator
from uuid import UUID
from app.models.user import UserRole, UserStatus


class UserBase(BaseModel):
    """Base user schema with common fields."""

    email: EmailStr = Field(..., description="User email address")
    full_name: str = Field(..., min_length=2, max_length=255, description="User full name")
    role: UserRole = Field(default=UserRole.MEMBER, description="User role")


class UserCreate(UserBase):
    """Schema for creating a new user."""

    password: str = Field(
        ...,
        min_length=12,
        max_length=100,
        description="User password (min 12 characters, must include uppercase, lowercase, digit, special char)",
    )

    @validator("password")
    def validate_password_strength(cls, v):
        """Validate password strength according to security requirements."""
        if not any(char.isupper() for char in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(char.islower() for char in v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not any(char.isdigit() for char in v):
            raise ValueError("Password must contain at least one digit")
        if not any(char in "!@#$%^&*()_+-=[]{}|;:,.<>?" for char in v):
            raise ValueError("Password must contain at least one special character")
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "email": "john.doe@evoketech.com",
                "full_name": "John Doe",
                "password": "SecurePassword123!",
                "role": "lead",
            }
        }


class UserUpdate(BaseModel):
    """Schema for updating a user."""

    email: Optional[EmailStr] = Field(None, description="User email address")
    full_name: Optional[str] = Field(None, min_length=2, max_length=255)
    role: Optional[UserRole] = None
    status: Optional[UserStatus] = None
    password: Optional[str] = Field(
        None, min_length=12, max_length=100, description="New password (optional)"
    )

    @validator("password")
    def validate_password_strength(cls, v):
        """Validate password strength if password is being updated."""
        if v is not None:
            if not any(char.isupper() for char in v):
                raise ValueError("Password must contain at least one uppercase letter")
            if not any(char.islower() for char in v):
                raise ValueError("Password must contain at least one lowercase letter")
            if not any(char.isdigit() for char in v):
                raise ValueError("Password must contain at least one digit")
            if not any(char in "!@#$%^&*()_+-=[]{}|;:,.<>?" for char in v):
                raise ValueError("Password must contain at least one special character")
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "full_name": "John Doe Updated",
                "status": "active",
            }
        }


class UserResponse(UserBase):
    """Schema for user response (excludes password)."""

    id: UUID = Field(..., description="User unique identifier")
    status: UserStatus = Field(..., description="User account status")
    last_login: Optional[datetime] = Field(None, description="Last login timestamp")
    created_at: datetime = Field(..., description="Account creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "email": "john.doe@evoketech.com",
                "full_name": "John Doe",
                "role": "lead",
                "status": "active",
                "last_login": "2025-11-01T10:30:00",
                "created_at": "2025-10-01T09:00:00",
                "updated_at": "2025-11-01T10:30:00",
            }
        }


class UserInDB(UserBase):
    """Schema for user with password hash (internal use)."""

    id: UUID
    hashed_password: str
    status: UserStatus
    failed_login_attempts: int
    last_failed_login: Optional[datetime]
    locked_until: Optional[datetime]
    last_login: Optional[datetime]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
