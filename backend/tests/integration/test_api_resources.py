"""
Integration tests for Resources API endpoints.
"""

import pytest
from httpx import AsyncClient
from app.models.resource import ResourceType


@pytest.mark.asyncio
class TestResourcesAPI:
    """Test suite for Resources API endpoints."""

    async def test_create_resource_as_admin(self, client: AsyncClient, admin_headers: dict):
        """Admin can create a resource."""
        payload = {
            "title": "Selenium Introduction",
            "description": "Comprehensive guide",
            "resource_type": ResourceType.PRESENTATION.value,
            "file_url": "/uploads/selenium-intro.pdf",
        }

        response = await client.post(
            "/api/v1/admin/resources", json=payload, headers=admin_headers
        )

        assert response.status_code == 201
        assert response.json()["title"] == "Selenium Introduction"

    async def test_get_resources_public(self, client: AsyncClient):
        """Public can view resources."""
        response = await client.get("/api/v1/resources")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
