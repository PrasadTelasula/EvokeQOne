"""
Integration tests for Team Members API endpoints.
"""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


@pytest.mark.asyncio
class TestTeamMembersAPI:
    """Test suite for Team Members API endpoints."""

    async def test_create_team_member_as_admin(
        self, client: AsyncClient, admin_headers: dict
    ):
        """Admin can create a team member."""
        payload = {
            "full_name": "John Doe",
            "role": "QA Engineer",
            "bio": "Senior QA Engineer with 5 years experience",
            "email": "john.doe@evoketech.com",
            "linkedin_url": "https://linkedin.com/in/johndoe",
            "display_order": 1,
            "is_active": True,
        }

        response = await client.post(
            "/api/v1/admin/team-members", json=payload, headers=admin_headers
        )

        assert response.status_code == 201
        data = response.json()
        assert data["full_name"] == "John Doe"
        assert data["role"] == "QA Engineer"
        assert data["email"] == "john.doe@evoketech.com"
        assert "id" in data

    async def test_create_team_member_unauthorized(self, client: AsyncClient):
        """Unauthorized user cannot create team member."""
        payload = {
            "full_name": "Test User",
            "role": "QA Engineer",
        }

        response = await client.post("/api/v1/admin/team-members", json=payload)

        assert response.status_code == 401

    async def test_create_team_member_as_member(
        self, client: AsyncClient, auth_headers: dict
    ):
        """Regular member cannot create team member."""
        payload = {
            "full_name": "Test User",
            "role": "QA Engineer",
        }

        response = await client.post(
            "/api/v1/admin/team-members", json=payload, headers=auth_headers
        )

        assert response.status_code == 403

    async def test_get_team_members_public(self, client: AsyncClient, admin_headers: dict):
        """Public can view team members list."""
        # Create some team members first
        for i in range(3):
            await client.post(
                "/api/v1/admin/team-members",
                json={
                    "full_name": f"Member {i}",
                    "role": "QA Engineer",
                    "display_order": i,
                },
                headers=admin_headers,
            )

        # Public access (no auth)
        response = await client.get("/api/v1/team-members")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) >= 3

    async def test_get_team_member_by_id(self, client: AsyncClient, admin_headers: dict):
        """Get a specific team member by ID."""
        # Create a team member
        create_response = await client.post(
            "/api/v1/admin/team-members",
            json={
                "full_name": "Jane Smith",
                "role": "QA Lead",
            },
            headers=admin_headers,
        )
        member_id = create_response.json()["id"]

        # Get the team member
        response = await client.get(f"/api/v1/team-members/{member_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == member_id
        assert data["full_name"] == "Jane Smith"

    async def test_get_team_member_not_found(self, client: AsyncClient):
        """Get non-existent team member returns 404."""
        import uuid

        non_existent_id = str(uuid.uuid4())
        response = await client.get(f"/api/v1/team-members/{non_existent_id}")

        assert response.status_code == 404

    async def test_update_team_member_as_admin(
        self, client: AsyncClient, admin_headers: dict
    ):
        """Admin can update a team member."""
        # Create a team member
        create_response = await client.post(
            "/api/v1/admin/team-members",
            json={
                "full_name": "Update Test",
                "role": "QA Engineer",
            },
            headers=admin_headers,
        )
        member_id = create_response.json()["id"]

        # Update the team member
        update_payload = {
            "full_name": "Updated Name",
            "role": "Senior QA Engineer",
            "bio": "Updated bio",
        }
        response = await client.put(
            f"/api/v1/admin/team-members/{member_id}",
            json=update_payload,
            headers=admin_headers,
        )

        assert response.status_code == 200
        data = response.json()
        assert data["full_name"] == "Updated Name"
        assert data["role"] == "Senior QA Engineer"
        assert data["bio"] == "Updated bio"

    async def test_delete_team_member_as_admin(
        self, client: AsyncClient, admin_headers: dict
    ):
        """Admin can delete a team member."""
        # Create a team member
        create_response = await client.post(
            "/api/v1/admin/team-members",
            json={
                "full_name": "Delete Test",
                "role": "QA Engineer",
            },
            headers=admin_headers,
        )
        member_id = create_response.json()["id"]

        # Delete the team member
        response = await client.delete(
            f"/api/v1/admin/team-members/{member_id}", headers=admin_headers
        )

        assert response.status_code == 204

        # Verify deletion (should return 404 or inactive)
        get_response = await client.get(f"/api/v1/team-members/{member_id}")
        assert get_response.status_code in [404, 200]
        if get_response.status_code == 200:
            # Soft delete
            assert get_response.json()["is_active"] is False

    async def test_create_team_member_validation_errors(
        self, client: AsyncClient, admin_headers: dict
    ):
        """API returns validation errors for invalid data."""
        # Missing required fields
        response = await client.post(
            "/api/v1/admin/team-members", json={}, headers=admin_headers
        )

        assert response.status_code == 422

        # Invalid email format
        response = await client.post(
            "/api/v1/admin/team-members",
            json={
                "full_name": "Test",
                "role": "QA Engineer",
                "email": "invalid-email",
            },
            headers=admin_headers,
        )

        assert response.status_code == 422
