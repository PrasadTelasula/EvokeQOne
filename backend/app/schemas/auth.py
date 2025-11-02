"""
Pydantic schemas for authentication endpoints.
"""
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from uuid import UUID


class LoginRequest(BaseModel):
    """Login request schema."""

    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=8, description="User password")

    class Config:
        json_schema_extra = {
            "example": {"email": "admin@evoketech.com", "password": "SecurePassword123!"}
        }


class Token(BaseModel):
    """Token response schema."""

    access_token: str = Field(..., description="JWT access token")
    refresh_token: str = Field(..., description="JWT refresh token")
    token_type: str = Field(default="bearer", description="Token type")

    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
            }
        }


class TokenPayload(BaseModel):
    """JWT token payload schema."""

    sub: UUID = Field(..., description="User ID (subject)")
    email: str = Field(..., description="User email")
    role: str = Field(..., description="User role")
    type: str = Field(..., description="Token type (access or refresh)")
    exp: int = Field(..., description="Expiration timestamp")


class RefreshTokenRequest(BaseModel):
    """Refresh token request schema."""

    refresh_token: str = Field(..., description="JWT refresh token")

    class Config:
        json_schema_extra = {"example": {"refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."}}


class LogoutResponse(BaseModel):
    """Logout response schema."""

    message: str = Field(default="Successfully logged out")

    class Config:
        json_schema_extra = {"example": {"message": "Successfully logged out"}}
