"""
Unit tests for Audit Logging CRUD operations.
"""

import pytest
import uuid
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import audit_log as crud_audit_log
from app.models.user import User
from app.models.audit_log import ActionType, EntityType


@pytest.mark.asyncio
class TestAuditLogCRUD:
    """Test suite for AuditLog CRUD operations."""

    async def test_create_audit_log(self, db_session: AsyncSession, admin_user: User):
        """Test creating an audit log entry."""
        audit_log = await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Created team member 'John Doe'",
            user_id=admin_user.id,
            entity_id=uuid.uuid4(),
            changes={"name": {"old": None, "new": "John Doe"}},
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
            request_path="/api/v1/admin/team-members",
            success=True,
        )

        assert audit_log.id is not None
        assert audit_log.action_type == ActionType.CREATE
        assert audit_log.entity_type == EntityType.TEAM_MEMBER
        assert audit_log.description == "Created team member 'John Doe'"
        assert audit_log.user_id == admin_user.id
        assert audit_log.ip_address == "192.168.1.1"
        assert audit_log.success is True

    async def test_create_audit_log_failed_login(self, db_session: AsyncSession):
        """Test creating an audit log for failed login (no user_id)."""
        audit_log = await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.FAILED_LOGIN,
            entity_type=EntityType.SYSTEM,
            description="Failed login attempt for email: hacker@test.com",
            user_id=None,
            ip_address="192.168.1.100",
            success=False,
            error_message="Invalid credentials",
        )

        assert audit_log.id is not None
        assert audit_log.action_type == ActionType.FAILED_LOGIN
        assert audit_log.user_id is None
        assert audit_log.success is False
        assert audit_log.error_message == "Invalid credentials"

    async def test_get_audit_log(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving an audit log entry by ID."""
        created_log = await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.UPDATE,
            entity_type=EntityType.TOOL,
            description="Updated tool 'Selenium'",
            user_id=admin_user.id,
        )

        retrieved_log = await crud_audit_log.get_audit_log(db_session, created_log.id)

        assert retrieved_log is not None
        assert retrieved_log.id == created_log.id
        assert retrieved_log.description == "Updated tool 'Selenium'"

    async def test_get_audit_logs_by_user(
        self, db_session: AsyncSession, admin_user: User, lead_user: User
    ):
        """Test retrieving audit logs filtered by user."""
        # Create logs for different users
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Admin action",
            user_id=admin_user.id,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.UPDATE,
            entity_type=EntityType.TOOL,
            description="Lead action",
            user_id=lead_user.id,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.DELETE,
            entity_type=EntityType.RESOURCE,
            description="Another admin action",
            user_id=admin_user.id,
        )

        admin_logs = await crud_audit_log.get_audit_logs(db_session, user_id=admin_user.id)

        assert len(admin_logs) == 2
        assert all(log.user_id == admin_user.id for log in admin_logs)

    async def test_get_audit_logs_by_entity_type(
        self, db_session: AsyncSession, admin_user: User
    ):
        """Test retrieving audit logs filtered by entity type."""
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Created team member",
            user_id=admin_user.id,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TOOL,
            description="Created tool",
            user_id=admin_user.id,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.UPDATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Updated team member",
            user_id=admin_user.id,
        )

        team_logs = await crud_audit_log.get_audit_logs(
            db_session, entity_type=EntityType.TEAM_MEMBER
        )

        assert len(team_logs) == 2
        assert all(log.entity_type == EntityType.TEAM_MEMBER for log in team_logs)

    async def test_get_audit_logs_by_action_type(
        self, db_session: AsyncSession, admin_user: User
    ):
        """Test retrieving audit logs filtered by action type."""
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Created team member",
            user_id=admin_user.id,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.DELETE,
            entity_type=EntityType.TOOL,
            description="Deleted tool",
            user_id=admin_user.id,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.DELETE,
            entity_type=EntityType.RESOURCE,
            description="Deleted resource",
            user_id=admin_user.id,
        )

        delete_logs = await crud_audit_log.get_audit_logs(
            db_session, action_type=ActionType.DELETE
        )

        assert len(delete_logs) == 2
        assert all(log.action_type == ActionType.DELETE for log in delete_logs)

    async def test_get_audit_logs_success_filter(
        self, db_session: AsyncSession, admin_user: User
    ):
        """Test retrieving audit logs filtered by success status."""
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Successful creation",
            user_id=admin_user.id,
            success=True,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TOOL,
            description="Failed creation",
            user_id=admin_user.id,
            success=False,
            error_message="Validation error",
        )

        failed_logs = await crud_audit_log.get_audit_logs(db_session, success_only=False)
        successful_logs = await crud_audit_log.get_audit_logs(db_session, success_only=True)

        assert len(failed_logs) == 2  # Both successful and failed
        assert len(successful_logs) == 1  # Only successful
        assert all(log.success for log in successful_logs)

    async def test_get_entity_audit_trail(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving complete audit trail for a specific entity."""
        entity_id = uuid.uuid4()

        # Create multiple log entries for the same entity
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Created team member",
            user_id=admin_user.id,
            entity_id=entity_id,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.UPDATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Updated team member name",
            user_id=admin_user.id,
            entity_id=entity_id,
        )
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.UPDATE,
            entity_type=EntityType.TEAM_MEMBER,
            description="Updated team member role",
            user_id=admin_user.id,
            entity_id=entity_id,
        )

        # Create log for different entity (should not be included)
        await crud_audit_log.create_audit_log(
            db_session,
            action_type=ActionType.CREATE,
            entity_type=EntityType.TOOL,
            description="Created different entity",
            user_id=admin_user.id,
            entity_id=uuid.uuid4(),
        )

        audit_trail = await crud_audit_log.get_entity_audit_trail(
            db_session, EntityType.TEAM_MEMBER, entity_id
        )

        assert len(audit_trail) == 3
        assert all(log.entity_id == entity_id for log in audit_trail)
        assert all(log.entity_type == EntityType.TEAM_MEMBER for log in audit_trail)
