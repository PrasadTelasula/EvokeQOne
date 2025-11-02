"""
Integration tests for Audit Logs API endpoints.
"""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
class TestAuditLogsAPI:
    """Test suite for Audit Logs API endpoints."""

    async def test_get_audit_logs_as_admin(self, client: AsyncClient, admin_headers: dict):
        """Admin can view audit logs."""
        response = await client.get("/api/v1/admin/audit-logs", headers=admin_headers)

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    async def test_get_audit_logs_unauthorized(self, client: AsyncClient):
        """Unauthorized user cannot view audit logs."""
        response = await client.get("/api/v1/admin/audit-logs")

        assert response.status_code == 401

    async def test_audit_log_created_on_action(
        self, client: AsyncClient, admin_headers: dict
    ):
        """Audit log is created when admin performs action."""
        # Perform an action (create team member)
        await client.post(
            "/api/v1/admin/team-members",
            json={"full_name": "Test", "role": "QA Engineer"},
            headers=admin_headers,
        )

        # Check audit logs
        response = await client.get("/api/v1/admin/audit-logs", headers=admin_headers)

        assert response.status_code == 200
        logs = response.json()
        # Should have at least one log entry
        assert len(logs) > 0
