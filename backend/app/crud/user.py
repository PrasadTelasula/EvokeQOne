"""
CRUD operations for User model.
"""
from datetime import datetime, timedelta
from typing import Optional
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User, UserStatus
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import get_password_hash, verify_password
from app.core.config import settings


async def get_user_by_id(db: AsyncSession, user_id: UUID) -> Optional[User]:
    """
    Get user by ID.

    Args:
        db: Database session
        user_id: User UUID

    Returns:
        User object if found, None otherwise
    """
    result = await db.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()


async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    """
    Get user by email address.

    Args:
        db: Database session
        email: User email address

    Returns:
        User object if found, None otherwise
    """
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()


async def get_users(
    db: AsyncSession, skip: int = 0, limit: int = 100
) -> list[User]:
    """
    Get all users with pagination.

    Args:
        db: Database session
        skip: Number of records to skip
        limit: Maximum number of records to return

    Returns:
        List of User objects
    """
    result = await db.execute(select(User).offset(skip).limit(limit))
    return list(result.scalars().all())


async def create_user(db: AsyncSession, user_in: UserCreate) -> User:
    """
    Create a new user.

    Args:
        db: Database session
        user_in: User creation schema

    Returns:
        Created User object
    """
    user = User(
        email=user_in.email,
        hashed_password=get_password_hash(user_in.password),
        full_name=user_in.full_name,
        role=user_in.role,
        status=UserStatus.ACTIVE,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def update_user(db: AsyncSession, user_id: UUID, user_in: UserUpdate) -> Optional[User]:
    """
    Update an existing user.

    Args:
        db: Database session
        user_id: User UUID
        user_in: User update schema

    Returns:
        Updated User object if found, None otherwise
    """
    user = await get_user_by_id(db, user_id)
    if not user:
        return None

    update_data = user_in.model_dump(exclude_unset=True)

    # Hash password if it's being updated
    if "password" in update_data:
        update_data["hashed_password"] = get_password_hash(update_data.pop("password"))

    for field, value in update_data.items():
        setattr(user, field, value)

    user.updated_at = datetime.utcnow()
    await db.commit()
    await db.refresh(user)
    return user


async def delete_user(db: AsyncSession, user_id: UUID) -> bool:
    """
    Delete a user (soft delete by setting status to inactive).

    Args:
        db: Database session
        user_id: User UUID

    Returns:
        True if deleted, False if not found
    """
    user = await get_user_by_id(db, user_id)
    if not user:
        return False

    user.status = UserStatus.INACTIVE
    user.updated_at = datetime.utcnow()
    await db.commit()
    return True


async def authenticate_user(db: AsyncSession, email: str, password: str) -> Optional[User]:
    """
    Authenticate a user by email and password.

    Args:
        db: Database session
        email: User email
        password: Plain text password

    Returns:
        User object if authentication successful, None otherwise
    """
    user = await get_user_by_email(db, email)
    if not user:
        return None

    # Check if account is locked
    if user.is_locked:
        return None

    # Verify password
    if not verify_password(password, user.hashed_password):
        # Increment failed login attempts
        await increment_failed_login_attempts(db, user)
        return None

    # Password is correct - return user
    # TODO: Add last_login update and reset failed login attempts
    return user


async def increment_failed_login_attempts(db: AsyncSession, user: User) -> None:
    """
    Increment failed login attempts and lock account if threshold exceeded.

    Args:
        db: Database session
        user: User object
    """
    user.failed_login_attempts += 1
    user.last_failed_login = datetime.utcnow()

    # Lock account if max attempts exceeded
    if user.failed_login_attempts >= settings.MAX_FAILED_LOGIN_ATTEMPTS:
        user.locked_until = datetime.utcnow() + timedelta(
            minutes=settings.ACCOUNT_LOCKOUT_DURATION_MINUTES
        )

    await db.commit()


async def reset_failed_login_attempts(db: AsyncSession, user: User) -> None:
    """
    Reset failed login attempts after successful login.

    Args:
        db: Database session
        user: User object
    """
    user.failed_login_attempts = 0
    user.last_failed_login = None
    user.locked_until = None
    await db.commit()


async def unlock_user(db: AsyncSession, user_id: UUID) -> Optional[User]:
    """
    Manually unlock a user account.

    Args:
        db: Database session
        user_id: User UUID

    Returns:
        User object if unlocked, None if not found
    """
    user = await get_user_by_id(db, user_id)
    if not user:
        return None

    await reset_failed_login_attempts(db, user)
    await db.refresh(user)
    return user
