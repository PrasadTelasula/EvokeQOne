"""
Unit tests for Resource CRUD operations.
"""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import resource as crud_resource
from app.models.user import User
from app.models.resource import ResourceType
from app.schemas.resource import ResourceCreate, ResourceUpdate


@pytest.mark.asyncio
class TestResourceCRUD:
    """Test suite for Resource CRUD operations."""

    async def test_create_resource(self, db_session: AsyncSession, admin_user: User):
        """Test creating a resource."""
        resource_in = ResourceCreate(
            title="Introduction to Selenium",
            description="Comprehensive guide to Selenium WebDriver",
            resource_type=ResourceType.PRESENTATION,
            file_url="/uploads/selenium-intro.pdf",
            file_size_bytes=2048000,
            mime_type="application/pdf",
            tags="selenium,automation,testing",
            is_featured=True,
        )

        resource = await crud_resource.create_resource(db_session, resource_in, admin_user.id)

        assert resource.id is not None
        assert resource.title == "Introduction to Selenium"
        assert resource.resource_type == ResourceType.PRESENTATION
        assert resource.file_url == "/uploads/selenium-intro.pdf"
        assert resource.tags == "selenium,automation,testing"
        assert resource.is_featured is True
        assert resource.created_by_id == admin_user.id

    async def test_get_resource(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving a resource by ID."""
        resource_in = ResourceCreate(
            title="Test Resource",
            description="Test description",
            resource_type=ResourceType.DOCUMENT,
        )

        created_resource = await crud_resource.create_resource(
            db_session, resource_in, admin_user.id
        )
        retrieved_resource = await crud_resource.get_resource(db_session, created_resource.id)

        assert retrieved_resource is not None
        assert retrieved_resource.id == created_resource.id
        assert retrieved_resource.title == "Test Resource"

    async def test_get_resources_by_type(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving resources filtered by type."""
        resources_data = [
            ResourceCreate(
                title="Video Tutorial",
                description="Video",
                resource_type=ResourceType.VIDEO,
            ),
            ResourceCreate(
                title="Presentation",
                description="Slides",
                resource_type=ResourceType.PRESENTATION,
            ),
            ResourceCreate(
                title="Another Video",
                description="Video",
                resource_type=ResourceType.VIDEO,
            ),
        ]

        for resource_data in resources_data:
            await crud_resource.create_resource(db_session, resource_data, admin_user.id)

        video_resources = await crud_resource.get_resources(
            db_session, resource_type=ResourceType.VIDEO
        )

        assert len(video_resources) == 2
        assert all(res.resource_type == ResourceType.VIDEO for res in video_resources)

    async def test_get_featured_resources(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving featured resources only."""
        resources_data = [
            ResourceCreate(
                title="Featured Resource",
                description="Featured",
                resource_type=ResourceType.VIDEO,
                is_featured=True,
            ),
            ResourceCreate(
                title="Regular Resource",
                description="Not featured",
                resource_type=ResourceType.VIDEO,
                is_featured=False,
            ),
        ]

        for resource_data in resources_data:
            await crud_resource.create_resource(db_session, resource_data, admin_user.id)

        featured_resources = await crud_resource.get_resources(db_session, featured_only=True)

        assert len(featured_resources) == 1
        assert featured_resources[0].is_featured is True

    async def test_update_resource(self, db_session: AsyncSession, admin_user: User):
        """Test updating a resource."""
        resource_in = ResourceCreate(
            title="Original Title",
            description="Original description",
            resource_type=ResourceType.DOCUMENT,
        )

        created_resource = await crud_resource.create_resource(
            db_session, resource_in, admin_user.id
        )

        update_data = ResourceUpdate(
            title="Updated Title",
            description="Updated description",
            resource_type=ResourceType.PRESENTATION,
            tags="updated,tags",
        )

        updated_resource = await crud_resource.update_resource(
            db_session, created_resource.id, update_data
        )

        assert updated_resource is not None
        assert updated_resource.title == "Updated Title"
        assert updated_resource.resource_type == ResourceType.PRESENTATION
        assert updated_resource.tags == "updated,tags"

    async def test_delete_resource(self, db_session: AsyncSession, admin_user: User):
        """Test soft deleting a resource."""
        resource_in = ResourceCreate(
            title="Delete Test",
            description="This will be deleted",
            resource_type=ResourceType.DOCUMENT,
        )

        created_resource = await crud_resource.create_resource(
            db_session, resource_in, admin_user.id
        )
        result = await crud_resource.delete_resource(db_session, created_resource.id)

        assert result is True

        deleted_resource = await crud_resource.get_resource(db_session, created_resource.id)
        assert deleted_resource is not None
        assert deleted_resource.is_active is False
