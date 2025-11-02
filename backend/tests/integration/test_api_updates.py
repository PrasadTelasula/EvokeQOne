"""
Integration tests for Updates API endpoints.
"""

import pytest
from datetime import date
from httpx import AsyncClient

from app.models.update import UpdatePriority


@pytest.mark.asyncio
class TestUpdatesAPI:
    """Test suite for Updates API endpoints."""

    async def test_create_update_as_admin(self, client: AsyncClient, admin_headers: dict):
        """Admin can create an update."""
        payload = {
            "title": "New Testing Framework Released",
            "content": "We are excited to announce...",
            "priority": UpdatePriority.HIGH.value,
            "published_date": str(date.today()),
        }

        response = await client.post(
            "/api/v1/admin/updates", json=payload, headers=admin_headers
        )

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "New Testing Framework Released"
        assert data["priority"] == UpdatePriority.HIGH.value

    async def test_get_updates_public(self, client: AsyncClient, admin_headers: dict):
        """Public can view updates."""
        # Create updates
        for i in range(2):
            await client.post(
                "/api/v1/admin/updates",
                json={
                    "title": f"Update {i}",
                    "content": "Content",
                    "priority": UpdatePriority.MEDIUM.value,
                },
                headers=admin_headers,
            )

        response = await client.get("/api/v1/updates")

        assert response.status_code == 200
        assert isinstance(response.json(), list)

    async def test_filter_updates_by_priority(
        self, client: AsyncClient, admin_headers: dict
    ):
        """Filter updates by priority level."""
        # Create updates with different priorities
        await client.post(
            "/api/v1/admin/updates",
            json={
                "title": "High Priority",
                "content": "Content",
                "priority": UpdatePriority.HIGH.value,
            },
            headers=admin_headers,
        )

        response = await client.get(f"/api/v1/updates?priority={UpdatePriority.HIGH.value}")

        assert response.status_code == 200
        data = response.json()
        assert all(update["priority"] == UpdatePriority.HIGH.value for update in data)

    async def test_update_update_as_admin(self, client: AsyncClient, admin_headers: dict):
        """Admin can update an announcement."""
        # Create update
        create_response = await client.post(
            "/api/v1/admin/updates",
            json={
                "title": "Original",
                "content": "Original content",
                "priority": UpdatePriority.LOW.value,
            },
            headers=admin_headers,
        )
        update_id = create_response.json()["id"]

        # Update it
        response = await client.put(
            f"/api/v1/admin/updates/{update_id}",
            json={"title": "Updated", "priority": UpdatePriority.URGENT.value},
            headers=admin_headers,
        )

        assert response.status_code == 200
        assert response.json()["title"] == "Updated"
        assert response.json()["priority"] == UpdatePriority.URGENT.value

    async def test_delete_update_as_admin(self, client: AsyncClient, admin_headers: dict):
        """Admin can delete an update."""
        create_response = await client.post(
            "/api/v1/admin/updates",
            json={"title": "Delete Me", "content": "Content", "priority": "low"},
            headers=admin_headers,
        )
        update_id = create_response.json()["id"]

        response = await client.delete(
            f"/api/v1/admin/updates/{update_id}", headers=admin_headers
        )

        assert response.status_code == 204
