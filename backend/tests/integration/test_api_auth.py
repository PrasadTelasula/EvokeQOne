"""
Integration tests for authentication API endpoints.
"""
import pytest
from httpx import AsyncClient
from app.models.user import User
from app.core.config import settings


@pytest.mark.asyncio
class TestLoginEndpoint:
    """Test POST /api/v1/auth/login endpoint."""

    async def test_login_success(self, client: AsyncClient, test_user: User, test_user_password: str):
        """Test successful login with valid credentials."""
        response = await client.post(
            f"{settings.API_V1_STR}/auth/login",
            json={"email": test_user.email, "password": test_user_password},
        )

        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"
        assert len(data["access_token"]) > 0
        assert len(data["refresh_token"]) > 0

    async def test_login_invalid_password(self, client: AsyncClient, test_user: User):
        """Test login with invalid password."""
        response = await client.post(
            f"{settings.API_V1_STR}/auth/login",
            json={"email": test_user.email, "password": "WrongPassword123!"},
        )

        assert response.status_code == 401
        assert "detail" in response.json()

    async def test_login_nonexistent_user(self, client: AsyncClient):
        """Test login with non-existent user."""
        response = await client.post(
            f"{settings.API_V1_STR}/auth/login",
            json={"email": "nonexistent@example.com", "password": "Password123!"},
        )

        assert response.status_code == 401

    async def test_login_invalid_email_format(self, client: AsyncClient):
        """Test login with invalid email format."""
        response = await client.post(
            f"{settings.API_V1_STR}/auth/login",
            json={"email": "invalid-email", "password": "Password123!"},
        )

        assert response.status_code == 422  # Validation error

    async def test_login_missing_password(self, client: AsyncClient):
        """Test login with missing password."""
        response = await client.post(
            f"{settings.API_V1_STR}/auth/login", json={"email": "test@example.com"}
        )

        assert response.status_code == 422  # Validation error

    async def test_login_account_lockout(self, client: AsyncClient, test_user: User):
        """Test account lockout after multiple failed attempts."""
        # Make MAX_LOGIN_ATTEMPTS failed login attempts
        for _ in range(settings.MAX_FAILED_LOGIN_ATTEMPTS):
            response = await client.post(
                f"{settings.API_V1_STR}/auth/login",
                json={"email": test_user.email, "password": "WrongPassword123!"},
            )
            assert response.status_code == 401

        # Next attempt should result in account locked
        response = await client.post(
            f"{settings.API_V1_STR}/auth/login",
            json={"email": test_user.email, "password": "WrongPassword123!"},
        )

        assert response.status_code == 423  # Account locked


@pytest.mark.asyncio
class TestRefreshTokenEndpoint:
    """Test POST /api/v1/auth/refresh endpoint."""

    async def test_refresh_token_success(
        self, client: AsyncClient, test_user: User, test_user_password: str
    ):
        """Test successful token refresh."""
        # First, login to get refresh token
        login_response = await client.post(
            f"{settings.API_V1_STR}/auth/login",
            json={"email": test_user.email, "password": test_user_password},
        )
        refresh_token = login_response.json()["refresh_token"]

        # Use refresh token to get new access token
        response = await client.post(
            f"{settings.API_V1_STR}/auth/refresh", json={"refresh_token": refresh_token}
        )

        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"

    async def test_refresh_token_invalid(self, client: AsyncClient):
        """Test refresh with invalid token."""
        response = await client.post(
            f"{settings.API_V1_STR}/auth/refresh", json={"refresh_token": "invalid.token.here"}
        )

        assert response.status_code == 401

    async def test_refresh_token_with_access_token(
        self, client: AsyncClient, test_user: User, test_user_password: str
    ):
        """Test that access token cannot be used for refresh."""
        # Login to get access token
        login_response = await client.post(
            f"{settings.API_V1_STR}/auth/login",
            json={"email": test_user.email, "password": test_user_password},
        )
        access_token = login_response.json()["access_token"]

        # Try to use access token for refresh (should fail)
        response = await client.post(
            f"{settings.API_V1_STR}/auth/refresh", json={"refresh_token": access_token}
        )

        assert response.status_code == 401


@pytest.mark.asyncio
class TestLogoutEndpoint:
    """Test POST /api/v1/auth/logout endpoint."""

    async def test_logout_success(self, client: AsyncClient, auth_headers: dict):
        """Test successful logout."""
        response = await client.post(f"{settings.API_V1_STR}/auth/logout", headers=auth_headers)

        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert data["message"] == "Successfully logged out"

    async def test_logout_without_token(self, client: AsyncClient):
        """Test logout without authentication token."""
        response = await client.post(f"{settings.API_V1_STR}/auth/logout")

        assert response.status_code == 403  # Forbidden (no token)

    async def test_logout_invalid_token(self, client: AsyncClient):
        """Test logout with invalid token."""
        response = await client.post(
            f"{settings.API_V1_STR}/auth/logout",
            headers={"Authorization": "Bearer invalid.token.here"},
        )

        assert response.status_code == 401


@pytest.mark.asyncio
class TestGetCurrentUserEndpoint:
    """Test GET /api/v1/auth/me endpoint."""

    async def test_get_current_user_success(
        self, client: AsyncClient, auth_headers: dict, test_user: User
    ):
        """Test getting current user info."""
        response = await client.get(f"{settings.API_V1_STR}/auth/me", headers=auth_headers)

        assert response.status_code == 200
        data = response.json()
        assert data["email"] == test_user.email
        assert data["full_name"] == test_user.full_name
        assert data["role"] == test_user.role.value
        assert "password" not in data  # Password should not be exposed

    async def test_get_current_user_without_token(self, client: AsyncClient):
        """Test getting current user without authentication."""
        response = await client.get(f"{settings.API_V1_STR}/auth/me")

        assert response.status_code == 403

    async def test_get_current_user_invalid_token(self, client: AsyncClient):
        """Test getting current user with invalid token."""
        response = await client.get(
            f"{settings.API_V1_STR}/auth/me",
            headers={"Authorization": "Bearer invalid.token.here"},
        )

        assert response.status_code == 401

    async def test_get_current_user_different_roles(
        self, client: AsyncClient, admin_user: User, admin_password: str
    ):
        """Test that different users get their own info."""
        # Login as admin
        login_response = await client.post(
            f"{settings.API_V1_STR}/auth/login",
            json={"email": admin_user.email, "password": admin_password},
        )
        admin_token = login_response.json()["access_token"]

        # Get admin user info
        response = await client.get(
            f"{settings.API_V1_STR}/auth/me", headers={"Authorization": f"Bearer {admin_token}"}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["email"] == admin_user.email
        assert data["role"] == "admin"
