"""
Integration tests for Tools API endpoints.
"""

import pytest
from httpx import AsyncClient

from app.models.tool import ToolCategory


@pytest.mark.asyncio
class TestToolsAPI:
    """Test suite for Tools API endpoints."""

    async def test_create_tool_as_admin(self, client: AsyncClient, admin_headers: dict):
        """Admin can create a tool."""
        payload = {
            "name": "Selenium",
            "description": "Browser automation framework",
            "category": ToolCategory.AUTOMATION.value,
            "documentation_url": "https://selenium.dev/docs",
            "is_featured": True,
        }

        response = await client.post(
            "/api/v1/admin/tools", json=payload, headers=admin_headers
        )

        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Selenium"
        assert data["category"] == ToolCategory.AUTOMATION.value
        assert data["is_featured"] is True

    async def test_get_tools_public(self, client: AsyncClient, admin_headers: dict):
        """Public can view tools."""
        # Create tools
        for i in range(2):
            await client.post(
                "/api/v1/admin/tools",
                json={
                    "name": f"Tool {i}",
                    "description": "Description",
                    "category": ToolCategory.AUTOMATION.value,
                },
                headers=admin_headers,
            )

        response = await client.get("/api/v1/tools")

        assert response.status_code == 200
        assert isinstance(response.json(), list)

    async def test_filter_tools_by_category(
        self, client: AsyncClient, admin_headers: dict
    ):
        """Filter tools by category."""
        await client.post(
            "/api/v1/admin/tools",
            json={
                "name": "Automation Tool",
                "description": "Desc",
                "category": ToolCategory.AUTOMATION.value,
            },
            headers=admin_headers,
        )
        await client.post(
            "/api/v1/admin/tools",
            json={
                "name": "Performance Tool",
                "description": "Desc",
                "category": ToolCategory.PERFORMANCE.value,
            },
            headers=admin_headers,
        )

        response = await client.get(f"/api/v1/tools?category={ToolCategory.AUTOMATION.value}")

        assert response.status_code == 200
        data = response.json()
        assert all(tool["category"] == ToolCategory.AUTOMATION.value for tool in data)

    async def test_get_featured_tools(self, client: AsyncClient, admin_headers: dict):
        """Get only featured tools."""
        await client.post(
            "/api/v1/admin/tools",
            json={
                "name": "Featured",
                "description": "Desc",
                "category": ToolCategory.AUTOMATION.value,
                "is_featured": True,
            },
            headers=admin_headers,
        )

        response = await client.get("/api/v1/tools?featured=true")

        assert response.status_code == 200
        data = response.json()
        assert all(tool["is_featured"] for tool in data)
