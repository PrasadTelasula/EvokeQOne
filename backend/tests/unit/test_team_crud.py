"""
Unit tests for Team Member CRUD operations.
"""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import team_member as crud_team_member
from app.models.user import User
from app.schemas.team_member import TeamMemberCreate, TeamMemberUpdate


@pytest.mark.asyncio
class TestTeamMemberCRUD:
    """Test suite for TeamMember CRUD operations."""

    async def test_create_team_member(self, db_session: AsyncSession, admin_user: User):
        """Test creating a team member."""
        team_member_in = TeamMemberCreate(
            full_name="John Doe",
            role="QA Engineer",
            bio="Experienced QA Engineer with 5 years in automation testing",
            email="john.doe@evoketech.com",
            linkedin_url="https://linkedin.com/in/johndoe",
            photo_url=None,
            display_order=1,
            is_active=True,
        )

        team_member = await crud_team_member.create_team_member(
            db_session, team_member_in, admin_user.id
        )

        assert team_member.id is not None
        assert team_member.full_name == "John Doe"
        assert team_member.role == "QA Engineer"
        assert team_member.bio == "Experienced QA Engineer with 5 years in automation testing"
        assert team_member.email == "john.doe@evoketech.com"
        assert team_member.linkedin_url == "https://linkedin.com/in/johndoe"
        assert team_member.display_order == 1
        assert team_member.is_active is True
        assert team_member.created_by_id == admin_user.id

    async def test_get_team_member(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving a team member by ID."""
        team_member_in = TeamMemberCreate(
            full_name="Jane Smith",
            role="QA Lead",
            bio="QA Lead with expertise in test strategy",
            email="jane.smith@evoketech.com",
        )

        created_member = await crud_team_member.create_team_member(
            db_session, team_member_in, admin_user.id
        )

        retrieved_member = await crud_team_member.get_team_member(db_session, created_member.id)

        assert retrieved_member is not None
        assert retrieved_member.id == created_member.id
        assert retrieved_member.full_name == "Jane Smith"
        assert retrieved_member.role == "QA Lead"

    async def test_get_team_member_not_found(self, db_session: AsyncSession):
        """Test retrieving a non-existent team member."""
        import uuid

        non_existent_id = uuid.uuid4()
        team_member = await crud_team_member.get_team_member(db_session, non_existent_id)

        assert team_member is None

    async def test_get_team_members(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving all team members."""
        # Create multiple team members
        members_data = [
            TeamMemberCreate(
                full_name="Member 1", role="QA Engineer", display_order=1, is_active=True
            ),
            TeamMemberCreate(
                full_name="Member 2", role="Automation Engineer", display_order=2, is_active=True
            ),
            TeamMemberCreate(
                full_name="Member 3", role="Performance Tester", display_order=3, is_active=False
            ),
        ]

        for member_data in members_data:
            await crud_team_member.create_team_member(db_session, member_data, admin_user.id)

        # Get active members only
        active_members = await crud_team_member.get_team_members(
            db_session, active_only=True
        )

        assert len(active_members) == 2
        assert all(member.is_active for member in active_members)

        # Get all members
        all_members = await crud_team_member.get_team_members(
            db_session, active_only=False
        )

        assert len(all_members) == 3

    async def test_update_team_member(self, db_session: AsyncSession, admin_user: User):
        """Test updating a team member."""
        team_member_in = TeamMemberCreate(
            full_name="Update Test",
            role="QA Engineer",
            bio="Original bio",
        )

        created_member = await crud_team_member.create_team_member(
            db_session, team_member_in, admin_user.id
        )

        # Update the team member
        update_data = TeamMemberUpdate(
            full_name="Updated Name",
            role="Senior QA Engineer",
            bio="Updated bio with new information",
            linkedin_url="https://linkedin.com/in/updated",
        )

        updated_member = await crud_team_member.update_team_member(
            db_session, created_member.id, update_data
        )

        assert updated_member is not None
        assert updated_member.id == created_member.id
        assert updated_member.full_name == "Updated Name"
        assert updated_member.role == "Senior QA Engineer"
        assert updated_member.bio == "Updated bio with new information"
        assert updated_member.linkedin_url == "https://linkedin.com/in/updated"

    async def test_update_team_member_partial(self, db_session: AsyncSession, admin_user: User):
        """Test partial update of a team member."""
        team_member_in = TeamMemberCreate(
            full_name="Partial Update Test",
            role="QA Engineer",
            bio="Original bio",
        )

        created_member = await crud_team_member.create_team_member(
            db_session, team_member_in, admin_user.id
        )

        # Partial update - only role
        update_data = TeamMemberUpdate(role="Lead QA Engineer")

        updated_member = await crud_team_member.update_team_member(
            db_session, created_member.id, update_data
        )

        assert updated_member is not None
        assert updated_member.full_name == "Partial Update Test"  # Unchanged
        assert updated_member.role == "Lead QA Engineer"  # Changed
        assert updated_member.bio == "Original bio"  # Unchanged

    async def test_delete_team_member(self, db_session: AsyncSession, admin_user: User):
        """Test soft deleting a team member."""
        team_member_in = TeamMemberCreate(
            full_name="Delete Test",
            role="QA Engineer",
        )

        created_member = await crud_team_member.create_team_member(
            db_session, team_member_in, admin_user.id
        )

        # Soft delete
        result = await crud_team_member.delete_team_member(db_session, created_member.id)

        assert result is True

        # Verify soft delete
        deleted_member = await crud_team_member.get_team_member(db_session, created_member.id)
        assert deleted_member is not None
        assert deleted_member.is_active is False

    async def test_hard_delete_team_member(self, db_session: AsyncSession, admin_user: User):
        """Test permanently deleting a team member."""
        team_member_in = TeamMemberCreate(
            full_name="Hard Delete Test",
            role="QA Engineer",
        )

        created_member = await crud_team_member.create_team_member(
            db_session, team_member_in, admin_user.id
        )

        # Hard delete
        result = await crud_team_member.hard_delete_team_member(db_session, created_member.id)

        assert result is True

        # Verify hard delete
        deleted_member = await crud_team_member.get_team_member(db_session, created_member.id)
        assert deleted_member is None

    async def test_delete_non_existent_team_member(self, db_session: AsyncSession):
        """Test deleting a non-existent team member."""
        import uuid

        non_existent_id = uuid.uuid4()
        result = await crud_team_member.delete_team_member(db_session, non_existent_id)

        assert result is False
