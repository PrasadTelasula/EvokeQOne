"""
FastAPI dependencies for authentication and authorization.
"""
from typing import Callable
from uuid import UUID
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.core.security import decode_token
from app.crud.user import get_user_by_id
from app.models.user import User, UserRole
from app.core.exceptions import (
    AuthenticationError,
    AuthorizationError,
    InvalidTokenError,
    UserInactiveError,
)

# HTTP Bearer token security scheme
security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
) -> User:
    """
    Dependency to get the current authenticated user from JWT token.

    Args:
        credentials: HTTP Bearer token from request header
        db: Database session

    Returns:
        User: Current authenticated user

    Raises:
        InvalidTokenError: If token is invalid or expired
        AuthenticationError: If user not found
    """
    token = credentials.credentials

    # Decode and validate token
    payload = decode_token(token)
    if payload is None:
        raise InvalidTokenError()

    # Verify token type
    if payload.get("type") != "access":
        raise InvalidTokenError(detail="Invalid token type. Access token required.")

    # Extract user ID from token
    user_id_str = payload.get("sub")
    if user_id_str is None:
        raise InvalidTokenError(detail="Token missing user ID")

    try:
        user_id = UUID(user_id_str)
    except ValueError:
        raise InvalidTokenError(detail="Invalid user ID in token")

    # Get user from database
    user = await get_user_by_id(db, user_id)
    if user is None:
        raise AuthenticationError(detail="User not found")

    return user


async def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Dependency to ensure current user is active.

    Args:
        current_user: Current authenticated user

    Returns:
        User: Active user

    Raises:
        UserInactiveError: If user is inactive
    """
    if not current_user.is_active:
        raise UserInactiveError()

    return current_user


def require_role(allowed_roles: list[UserRole]) -> Callable:
    """
    Dependency factory to check if user has required role.

    Args:
        allowed_roles: List of allowed user roles

    Returns:
        Dependency function that checks user role

    Usage:
        @router.get("/admin-only")
        async def admin_endpoint(
            current_user: User = Depends(require_role([UserRole.ADMIN]))
        ):
            ...
    """

    async def role_checker(current_user: User = Depends(get_current_active_user)) -> User:
        if current_user.role not in allowed_roles:
            raise AuthorizationError(
                detail=f"Insufficient permissions. Required roles: {[r.value for r in allowed_roles]}"
            )
        return current_user

    return role_checker


# Pre-configured role dependencies for common use cases
require_admin = require_role([UserRole.ADMIN])
require_admin_or_lead = require_role([UserRole.ADMIN, UserRole.LEAD])
