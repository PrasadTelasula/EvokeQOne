"""
Unit tests for Tool CRUD operations.
"""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import tool as crud_tool
from app.models.user import User
from app.models.tool import ToolCategory
from app.schemas.tool import ToolCreate, ToolUpdate


@pytest.mark.asyncio
class TestToolCRUD:
    """Test suite for Tool CRUD operations."""

    async def test_create_tool(self, db_session: AsyncSession, admin_user: User):
        """Test creating a tool."""
        tool_in = ToolCreate(
            name="Selenium",
            description="Browser automation framework for testing web applications",
            category=ToolCategory.AUTOMATION,
            documentation_url="https://selenium.dev/documentation",
            website_url="https://selenium.dev",
            is_featured=True,
        )

        tool = await crud_tool.create_tool(db_session, tool_in, admin_user.id)

        assert tool.id is not None
        assert tool.name == "Selenium"
        assert tool.category == ToolCategory.AUTOMATION
        assert tool.is_featured is True
        assert tool.created_by_id == admin_user.id

    async def test_get_tool(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving a tool by ID."""
        tool_in = ToolCreate(
            name="JMeter",
            description="Performance testing tool",
            category=ToolCategory.PERFORMANCE,
        )

        created_tool = await crud_tool.create_tool(db_session, tool_in, admin_user.id)
        retrieved_tool = await crud_tool.get_tool(db_session, created_tool.id)

        assert retrieved_tool is not None
        assert retrieved_tool.id == created_tool.id
        assert retrieved_tool.name == "JMeter"

    async def test_get_tools_by_category(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving tools filtered by category."""
        tools_data = [
            ToolCreate(
                name="Selenium",
                description="Automation tool",
                category=ToolCategory.AUTOMATION,
            ),
            ToolCreate(
                name="JMeter",
                description="Performance tool",
                category=ToolCategory.PERFORMANCE,
            ),
            ToolCreate(
                name="Playwright",
                description="Automation tool",
                category=ToolCategory.AUTOMATION,
            ),
        ]

        for tool_data in tools_data:
            await crud_tool.create_tool(db_session, tool_data, admin_user.id)

        automation_tools = await crud_tool.get_tools(
            db_session, category=ToolCategory.AUTOMATION
        )

        assert len(automation_tools) == 2
        assert all(tool.category == ToolCategory.AUTOMATION for tool in automation_tools)

    async def test_get_featured_tools(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving featured tools only."""
        tools_data = [
            ToolCreate(
                name="Featured Tool",
                description="Featured",
                category=ToolCategory.AUTOMATION,
                is_featured=True,
            ),
            ToolCreate(
                name="Regular Tool",
                description="Not featured",
                category=ToolCategory.AUTOMATION,
                is_featured=False,
            ),
        ]

        for tool_data in tools_data:
            await crud_tool.create_tool(db_session, tool_data, admin_user.id)

        featured_tools = await crud_tool.get_tools(db_session, featured_only=True)

        assert len(featured_tools) == 1
        assert featured_tools[0].is_featured is True

    async def test_update_tool(self, db_session: AsyncSession, admin_user: User):
        """Test updating a tool."""
        tool_in = ToolCreate(
            name="Original Name",
            description="Original description",
            category=ToolCategory.AUTOMATION,
        )

        created_tool = await crud_tool.create_tool(db_session, tool_in, admin_user.id)

        update_data = ToolUpdate(
            name="Updated Name",
            description="Updated description",
            category=ToolCategory.API_TESTING,
            is_featured=True,
        )

        updated_tool = await crud_tool.update_tool(db_session, created_tool.id, update_data)

        assert updated_tool is not None
        assert updated_tool.name == "Updated Name"
        assert updated_tool.category == ToolCategory.API_TESTING
        assert updated_tool.is_featured is True

    async def test_delete_tool(self, db_session: AsyncSession, admin_user: User):
        """Test soft deleting a tool."""
        tool_in = ToolCreate(
            name="Delete Test",
            description="This will be deleted",
            category=ToolCategory.AUTOMATION,
        )

        created_tool = await crud_tool.create_tool(db_session, tool_in, admin_user.id)
        result = await crud_tool.delete_tool(db_session, created_tool.id)

        assert result is True

        deleted_tool = await crud_tool.get_tool(db_session, created_tool.id)
        assert deleted_tool is not None
        assert deleted_tool.is_active is False
