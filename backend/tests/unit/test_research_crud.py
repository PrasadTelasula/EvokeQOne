"""
Unit tests for Research CRUD operations.
"""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import research as crud_research
from app.models.user import User
from app.models.research import ResearchStatus
from app.schemas.research import ResearchCreate, ResearchUpdate


@pytest.mark.asyncio
class TestResearchCRUD:
    """Test suite for Research CRUD operations."""

    async def test_create_research(self, db_session: AsyncSession, admin_user: User):
        """Test creating a research topic."""
        research_in = ResearchCreate(
            title="AI-Powered Test Generation",
            description="Investigate the use of AI for automated test case generation",
            objectives="Reduce manual test creation effort by 50%",
            status=ResearchStatus.PLANNED,
            assigned_to_id=admin_user.id,
        )

        research = await crud_research.create_research(db_session, research_in, admin_user.id)

        assert research.id is not None
        assert research.title == "AI-Powered Test Generation"
        assert research.status == ResearchStatus.PLANNED
        assert research.assigned_to_id == admin_user.id
        assert research.created_by_id == admin_user.id

    async def test_get_research(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving a research topic by ID."""
        research_in = ResearchCreate(
            title="Test Research",
            description="Test description",
            status=ResearchStatus.IN_PROGRESS,
        )

        created_research = await crud_research.create_research(
            db_session, research_in, admin_user.id
        )
        retrieved_research = await crud_research.get_research(db_session, created_research.id)

        assert retrieved_research is not None
        assert retrieved_research.id == created_research.id
        assert retrieved_research.title == "Test Research"

    async def test_get_research_by_status(self, db_session: AsyncSession, admin_user: User):
        """Test retrieving research topics filtered by status."""
        research_data = [
            ResearchCreate(
                title="Planned Research",
                description="Planned",
                status=ResearchStatus.PLANNED,
            ),
            ResearchCreate(
                title="In Progress Research",
                description="In progress",
                status=ResearchStatus.IN_PROGRESS,
            ),
            ResearchCreate(
                title="Another Planned",
                description="Planned",
                status=ResearchStatus.PLANNED,
            ),
        ]

        for research_item in research_data:
            await crud_research.create_research(db_session, research_item, admin_user.id)

        planned_research = await crud_research.get_research_topics(
            db_session, status=ResearchStatus.PLANNED
        )

        assert len(planned_research) == 2
        assert all(r.status == ResearchStatus.PLANNED for r in planned_research)

    async def test_get_research_by_assignee(
        self, db_session: AsyncSession, admin_user: User, lead_user: User
    ):
        """Test retrieving research topics filtered by assignee."""
        research_data = [
            ResearchCreate(
                title="Admin Research",
                description="Assigned to admin",
                status=ResearchStatus.IN_PROGRESS,
                assigned_to_id=admin_user.id,
            ),
            ResearchCreate(
                title="Lead Research",
                description="Assigned to lead",
                status=ResearchStatus.IN_PROGRESS,
                assigned_to_id=lead_user.id,
            ),
        ]

        for research_item in research_data:
            await crud_research.create_research(db_session, research_item, admin_user.id)

        admin_research = await crud_research.get_research_topics(
            db_session, assigned_to=admin_user.id
        )

        assert len(admin_research) == 1
        assert admin_research[0].assigned_to_id == admin_user.id

    async def test_update_research(self, db_session: AsyncSession, admin_user: User):
        """Test updating a research topic."""
        research_in = ResearchCreate(
            title="Original Title",
            description="Original description",
            status=ResearchStatus.PLANNED,
        )

        created_research = await crud_research.create_research(
            db_session, research_in, admin_user.id
        )

        update_data = ResearchUpdate(
            title="Updated Title",
            status=ResearchStatus.IN_PROGRESS,
            findings="Initial findings suggest promising results",
        )

        updated_research = await crud_research.update_research(
            db_session, created_research.id, update_data
        )

        assert updated_research is not None
        assert updated_research.title == "Updated Title"
        assert updated_research.status == ResearchStatus.IN_PROGRESS
        assert updated_research.findings == "Initial findings suggest promising results"

    async def test_delete_research(self, db_session: AsyncSession, admin_user: User):
        """Test soft deleting a research topic."""
        research_in = ResearchCreate(
            title="Delete Test",
            description="This will be deleted",
            status=ResearchStatus.PLANNED,
        )

        created_research = await crud_research.create_research(
            db_session, research_in, admin_user.id
        )
        result = await crud_research.delete_research(db_session, created_research.id)

        assert result is True

        deleted_research = await crud_research.get_research(db_session, created_research.id)
        assert deleted_research is not None
        assert deleted_research.is_active is False
