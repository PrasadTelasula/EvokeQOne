"""
Unit tests for User CRUD operations.
"""
import pytest
from uuid import uuid4
from app.crud.user import (
    get_user_by_id,
    get_user_by_email,
    get_users,
    create_user,
    update_user,
    delete_user,
)
from app.schemas.user import UserCreate, UserUpdate
from app.models.user import UserRole, UserStatus


@pytest.mark.asyncio
class TestUserCRUD:
    """Test User CRUD operations."""

    async def test_get_user_by_id(self, db_session, test_user):
        """Test getting user by ID."""
        user = await get_user_by_id(db_session, test_user.id)

        assert user is not None
        assert user.id == test_user.id
        assert user.email == test_user.email

    async def test_get_user_by_id_not_found(self, db_session):
        """Test getting user by non-existent ID."""
        user = await get_user_by_id(db_session, uuid4())

        assert user is None

    async def test_get_user_by_email(self, db_session, test_user):
        """Test getting user by email."""
        user = await get_user_by_email(db_session, test_user.email)

        assert user is not None
        assert user.email == test_user.email

    async def test_get_user_by_email_not_found(self, db_session):
        """Test getting user by non-existent email."""
        user = await get_user_by_email(db_session, "nonexistent@example.com")

        assert user is None

    async def test_get_users(self, db_session, test_user, admin_user):
        """Test getting all users."""
        users = await get_users(db_session)

        assert len(users) >= 2
        user_emails = [u.email for u in users]
        assert test_user.email in user_emails
        assert admin_user.email in user_emails

    async def test_get_users_pagination(self, db_session, test_user, admin_user):
        """Test getting users with pagination."""
        # Get first user
        users = await get_users(db_session, skip=0, limit=1)
        assert len(users) == 1

        # Get second user
        users = await get_users(db_session, skip=1, limit=1)
        assert len(users) == 1

    async def test_create_user(self, db_session):
        """Test creating a new user."""
        user_data = UserCreate(
            email="newuser@evoketech.com",
            full_name="New User",
            password="NewPassword123!",
            role=UserRole.MEMBER,
        )

        user = await create_user(db_session, user_data)

        assert user.id is not None
        assert user.email == user_data.email
        assert user.full_name == user_data.full_name
        assert user.role == user_data.role
        assert user.status == UserStatus.ACTIVE
        assert user.hashed_password != user_data.password  # Password should be hashed

    async def test_update_user(self, db_session, test_user):
        """Test updating a user."""
        update_data = UserUpdate(full_name="Updated Name", role=UserRole.LEAD)

        updated_user = await update_user(db_session, test_user.id, update_data)

        assert updated_user is not None
        assert updated_user.full_name == "Updated Name"
        assert updated_user.role == UserRole.LEAD

    async def test_update_user_password(self, db_session, test_user):
        """Test updating user password."""
        from app.core.security import verify_password

        new_password = "NewPassword456!"
        update_data = UserUpdate(password=new_password)

        updated_user = await update_user(db_session, test_user.id, update_data)

        assert updated_user is not None
        # Verify new password works
        assert verify_password(new_password, updated_user.hashed_password) is True
        # Verify old password doesn't work
        assert verify_password("TestPassword123!", updated_user.hashed_password) is False

    async def test_update_user_not_found(self, db_session):
        """Test updating non-existent user."""
        update_data = UserUpdate(full_name="Updated Name")
        updated_user = await update_user(db_session, uuid4(), update_data)

        assert updated_user is None

    async def test_delete_user(self, db_session, test_user):
        """Test deleting a user (soft delete)."""
        result = await delete_user(db_session, test_user.id)

        assert result is True

        # User should still exist but be inactive
        user = await get_user_by_id(db_session, test_user.id)
        assert user is not None
        assert user.status == UserStatus.INACTIVE

    async def test_delete_user_not_found(self, db_session):
        """Test deleting non-existent user."""
        result = await delete_user(db_session, uuid4())

        assert result is False
