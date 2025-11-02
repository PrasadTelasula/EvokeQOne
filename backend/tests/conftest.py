"""
Pytest configuration and fixtures for testing.
"""
import asyncio
from typing import AsyncGenerator, Generator
import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.pool import NullPool
from app.main import app
from app.db.session import get_db
from app.db.base import Base
from app.models.user import User, UserRole, UserStatus
from app.core.security import get_password_hash

# Test database URL (use in-memory SQLite for testing or separate test database)
TEST_DATABASE_URL = "postgresql+asyncpg://test_user:test_pass@localhost:5432/test_qa_portal"


# Create test engine
@pytest.fixture(scope="session")
def event_loop() -> Generator:
    """Create an event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def test_engine():
    """Create a test database engine."""
    engine = create_async_engine(
        TEST_DATABASE_URL,
        echo=False,
        poolclass=NullPool,
    )

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()


@pytest.fixture(scope="function")
async def db_session(test_engine) -> AsyncGenerator[AsyncSession, None]:
    """Create a test database session."""
    async_session = async_sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async with async_session() as session:
        yield session


@pytest.fixture(scope="function")
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """Create a test HTTP client with database session override."""

    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
async def test_user(db_session: AsyncSession) -> User:
    """Create a test user."""
    user = User(
        email="test@evoketech.com",
        hashed_password=get_password_hash("TestPassword123!"),
        full_name="Test User",
        role=UserRole.MEMBER,
        status=UserStatus.ACTIVE,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest.fixture(scope="function")
async def admin_user(db_session: AsyncSession) -> User:
    """Create an admin test user."""
    user = User(
        email="admin@evoketech.com",
        hashed_password=get_password_hash("AdminPassword123!"),
        full_name="Admin User",
        role=UserRole.ADMIN,
        status=UserStatus.ACTIVE,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest.fixture(scope="function")
async def lead_user(db_session: AsyncSession) -> User:
    """Create a lead test user."""
    user = User(
        email="lead@evoketech.com",
        hashed_password=get_password_hash("LeadPassword123!"),
        full_name="Lead User",
        role=UserRole.LEAD,
        status=UserStatus.ACTIVE,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest.fixture(scope="function")
def test_user_password() -> str:
    """Return test user password."""
    return "TestPassword123!"


@pytest.fixture(scope="function")
def admin_password() -> str:
    """Return admin user password."""
    return "AdminPassword123!"


@pytest.fixture(scope="function")
def lead_password() -> str:
    """Return lead user password."""
    return "LeadPassword123!"


@pytest.fixture(scope="function")
async def auth_headers(client: AsyncClient, test_user: User, test_user_password: str) -> dict:
    """Get authentication headers with JWT token for test user."""
    response = await client.post(
        "/api/v1/auth/login", json={"email": test_user.email, "password": test_user_password}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture(scope="function")
async def admin_headers(client: AsyncClient, admin_user: User, admin_password: str) -> dict:
    """Get authentication headers with JWT token for admin user."""
    response = await client.post(
        "/api/v1/auth/login", json={"email": admin_user.email, "password": admin_password}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
