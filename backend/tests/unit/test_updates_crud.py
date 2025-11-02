"""
Unit tests for Update CRUD operations.
"""

import pytest
from datetime import date
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import update as crud_update
from app.models.user import User
from app.models.update import UpdatePriority
from app.schemas.update import UpdateCreate, UpdateUpdate


@pytest.mark.asyncio
class TestUpdateCRUD:
    """Test suite for Update CRUD operations."""

    async def test_create_update(self, db_session: AsyncSession, admin_user: User):
        """Test creating an update/announcement."""
        update_in = UpdateCreate(
            title="New Testing Framework Released",
            content="We are excited to announce the release of our new testing framework...",
            priority=UpdatePriority.HIGH,
            published_date=date(2025, 11, 1),
            display_order=1,
            is_active=True,
        )

        update = await crud_update.create_update(db_session, update_in, admin_user.id)

        assert update.id is not None
        assert update.title == "New Testing Framework Released"
        assert update.content.startswith("We are excited")
        assert update.priority == UpdatePriority.HIGH
        assert update.published_date == date(2025, 11, 1)
        assert update.display_order == 1
        assert update.is_active is True
        assert update.created_by_id == admin_user.id

    async def test_get_update(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving an update by ID."""
        update_in = UpdateCreate(
            title="Test Update",
            content="This is a test update",
            priority=UpdatePriority.MEDIUM,
        )

        created_update = await crud_update.create_update(db_session, update_in, admin_user.id)
        retrieved_update = await crud_update.get_update(db_session, created_update.id)

        assert retrieved_update is not None
        assert retrieved_update.id == created_update.id
        assert retrieved_update.title == "Test Update"

    async def test_get_update_not_found(self, db_session: AsyncSession):
        """Test retrieving a non-existent update."""
        import uuid

        non_existent_id = uuid.uuid4()
        update = await crud_update.get_update(db_session, non_existent_id)

        assert update is None

    async def test_get_updates(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving all updates."""
        updates_data = [
            UpdateCreate(
                title="Update 1",
                content="Content 1",
                priority=UpdatePriority.HIGH,
                display_order=1,
                is_active=True,
            ),
            UpdateCreate(
                title="Update 2",
                content="Content 2",
                priority=UpdatePriority.MEDIUM,
                display_order=2,
                is_active=True,
            ),
            UpdateCreate(
                title="Update 3",
                content="Content 3",
                priority=UpdatePriority.LOW,
                display_order=3,
                is_active=False,
            ),
        ]

        for update_data in updates_data:
            await crud_update.create_update(db_session, update_data, admin_user.id)

        # Get active updates only
        active_updates = await crud_update.get_updates(db_session, active_only=True)
        assert len(active_updates) == 2
        assert all(update.is_active for update in active_updates)

        # Get all updates
        all_updates = await crud_update.get_updates(db_session, active_only=False)
        assert len(all_updates) == 3

    async def test_get_updates_by_priority(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving updates filtered by priority."""
        updates_data = [
            UpdateCreate(
                title="High Priority",
                content="Content",
                priority=UpdatePriority.HIGH,
            ),
            UpdateCreate(
                title="Medium Priority",
                content="Content",
                priority=UpdatePriority.MEDIUM,
            ),
            UpdateCreate(
                title="Another High",
                content="Content",
                priority=UpdatePriority.HIGH,
            ),
        ]

        for update_data in updates_data:
            await crud_update.create_update(db_session, update_data, admin_user.id)

        high_priority_updates = await crud_update.get_updates(
            db_session, priority=UpdatePriority.HIGH
        )

        assert len(high_priority_updates) == 2
        assert all(update.priority == UpdatePriority.HIGH for update in high_priority_updates)

    async def test_update_update(self, db_session: AsyncSession, admin_user: User):
        """Test updating an announcement."""
        update_in = UpdateCreate(
            title="Original Title",
            content="Original content",
            priority=UpdatePriority.LOW,
        )

        created_update = await crud_update.create_update(db_session, update_in, admin_user.id)

        # Update the announcement
        update_data = UpdateUpdate(
            title="Updated Title",
            content="Updated content with more details",
            priority=UpdatePriority.URGENT,
        )

        updated_update = await crud_update.update_update(
            db_session, created_update.id, update_data
        )

        assert updated_update is not None
        assert updated_update.id == created_update.id
        assert updated_update.title == "Updated Title"
        assert updated_update.content == "Updated content with more details"
        assert updated_update.priority == UpdatePriority.URGENT

    async def test_update_update_partial(self, db_session: AsyncSession, admin_user: User):
        """Test partial update of an announcement."""
        update_in = UpdateCreate(
            title="Partial Update Test",
            content="Original content",
            priority=UpdatePriority.MEDIUM,
        )

        created_update = await crud_update.create_update(db_session, update_in, admin_user.id)

        # Partial update - only priority
        update_data = UpdateUpdate(priority=UpdatePriority.HIGH)

        updated_update = await crud_update.update_update(
            db_session, created_update.id, update_data
        )

        assert updated_update is not None
        assert updated_update.title == "Partial Update Test"  # Unchanged
        assert updated_update.content == "Original content"  # Unchanged
        assert updated_update.priority == UpdatePriority.HIGH  # Changed

    async def test_delete_update(self, db_session: AsyncSession, admin_user: User):
        """Test soft deleting an update."""
        update_in = UpdateCreate(
            title="Delete Test",
            content="This will be deleted",
            priority=UpdatePriority.LOW,
        )

        created_update = await crud_update.create_update(db_session, update_in, admin_user.id)

        # Soft delete
        result = await crud_update.delete_update(db_session, created_update.id)

        assert result is True

        # Verify soft delete
        deleted_update = await crud_update.get_update(db_session, created_update.id)
        assert deleted_update is not None
        assert deleted_update.is_active is False

    async def test_hard_delete_update(self, db_session: AsyncSession, admin_user: User):
        """Test permanently deleting an update."""
        update_in = UpdateCreate(
            title="Hard Delete Test",
            content="This will be permanently deleted",
            priority=UpdatePriority.LOW,
        )

        created_update = await crud_update.create_update(db_session, update_in, admin_user.id)

        # Hard delete
        result = await crud_update.hard_delete_update(db_session, created_update.id)

        assert result is True

        # Verify hard delete
        deleted_update = await crud_update.get_update(db_session, created_update.id)
        assert deleted_update is None

    async def test_delete_non_existent_update(self, db_session: AsyncSession):
        """Test deleting a non-existent update."""
        import uuid

        non_existent_id = uuid.uuid4()
        result = await crud_update.delete_update(db_session, non_existent_id)

        assert result is False
