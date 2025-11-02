"""
Integration tests for Research API endpoints.
"""

import pytest
from httpx import AsyncClient
from app.models.research import ResearchStatus


@pytest.mark.asyncio
class TestResearchAPI:
    """Test suite for Research API endpoints."""

    async def test_create_research_as_admin(self, client: AsyncClient, admin_headers: dict):
        """Admin can create a research topic."""
        payload = {
            "title": "AI-Powered Testing",
            "description": "Investigate AI for test generation",
            "status": ResearchStatus.PLANNED.value,
        }

        response = await client.post(
            "/api/v1/admin/research", json=payload, headers=admin_headers
        )

        assert response.status_code == 201
        assert response.json()["title"] == "AI-Powered Testing"

    async def test_get_research_topics(self, client: AsyncClient):
        """Get research topics list."""
        response = await client.get("/api/v1/research")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
