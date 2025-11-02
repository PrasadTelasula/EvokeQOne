"""
Unit tests for authentication functionality.
"""
import pytest
from datetime import datetime, timedelta
from app.core.security import (
    get_password_hash,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
)
from app.crud.user import (
    authenticate_user,
    increment_failed_login_attempts,
    reset_failed_login_attempts,
)
from app.models.user import User, UserRole, UserStatus


class TestPasswordHashing:
    """Test password hashing functions."""

    def test_password_hash_and_verify(self):
        """Test password hashing and verification."""
        password = "TestPassword123!"
        hashed = get_password_hash(password)

        # Hash should be different from plain password
        assert hashed != password

        # Verification should succeed with correct password
        assert verify_password(password, hashed) is True

        # Verification should fail with incorrect password
        assert verify_password("WrongPassword123!", hashed) is False

    def test_same_password_different_hashes(self):
        """Test that same password produces different hashes (salt)."""
        password = "TestPassword123!"
        hash1 = get_password_hash(password)
        hash2 = get_password_hash(password)

        # Hashes should be different due to salt
        assert hash1 != hash2

        # But both should verify correctly
        assert verify_password(password, hash1) is True
        assert verify_password(password, hash2) is True


class TestJWTTokens:
    """Test JWT token creation and validation."""

    def test_create_access_token(self):
        """Test access token creation."""
        data = {"sub": "user-id-123", "email": "test@example.com", "role": "admin"}
        token = create_access_token(data)

        # Token should be a non-empty string
        assert isinstance(token, str)
        assert len(token) > 0

    def test_create_refresh_token(self):
        """Test refresh token creation."""
        data = {"sub": "user-id-123"}
        token = create_refresh_token(data)

        # Token should be a non-empty string
        assert isinstance(token, str)
        assert len(token) > 0

    def test_decode_valid_token(self):
        """Test decoding a valid token."""
        data = {"sub": "user-id-123", "email": "test@example.com", "role": "admin"}
        token = create_access_token(data)
        payload = decode_token(token)

        # Payload should contain original data
        assert payload is not None
        assert payload["sub"] == "user-id-123"
        assert payload["email"] == "test@example.com"
        assert payload["role"] == "admin"
        assert payload["type"] == "access"
        assert "exp" in payload

    def test_decode_invalid_token(self):
        """Test decoding an invalid token."""
        invalid_token = "invalid.token.here"
        payload = decode_token(invalid_token)

        # Should return None for invalid token
        assert payload is None

    def test_decode_expired_token(self):
        """Test decoding an expired token."""
        data = {"sub": "user-id-123", "email": "test@example.com"}
        # Create token with negative expiration (already expired)
        expired_token = create_access_token(data, expires_delta=timedelta(seconds=-10))
        payload = decode_token(expired_token)

        # Should return None for expired token
        assert payload is None

    def test_token_type_distinction(self):
        """Test that access and refresh tokens have different types."""
        data = {"sub": "user-id-123"}
        access_token = create_access_token(data)
        refresh_token = create_refresh_token(data)

        access_payload = decode_token(access_token)
        refresh_payload = decode_token(refresh_token)

        assert access_payload["type"] == "access"
        assert refresh_payload["type"] == "refresh"


@pytest.mark.asyncio
class TestUserAuthentication:
    """Test user authentication functions."""

    async def test_authenticate_valid_user(self, db_session, test_user, test_user_password):
        """Test authentication with valid credentials."""
        user = await authenticate_user(db_session, test_user.email, test_user_password)

        assert user is not None
        assert user.id == test_user.id
        assert user.email == test_user.email

    async def test_authenticate_invalid_password(self, db_session, test_user):
        """Test authentication with invalid password."""
        user = await authenticate_user(db_session, test_user.email, "WrongPassword123!")

        assert user is None

    async def test_authenticate_nonexistent_user(self, db_session):
        """Test authentication with non-existent user."""
        user = await authenticate_user(db_session, "nonexistent@example.com", "password")

        assert user is None

    async def test_failed_login_attempts_increment(self, db_session, test_user):
        """Test that failed login attempts are incremented."""
        initial_attempts = test_user.failed_login_attempts

        await increment_failed_login_attempts(db_session, test_user)
        await db_session.refresh(test_user)

        assert test_user.failed_login_attempts == initial_attempts + 1
        assert test_user.last_failed_login is not None

    async def test_account_lockout_after_max_attempts(self, db_session, test_user):
        """Test that account is locked after max failed attempts."""
        from app.core.config import settings

        # Set failed attempts to max - 1
        test_user.failed_login_attempts = settings.MAX_FAILED_LOGIN_ATTEMPTS - 1
        await db_session.commit()

        # One more failed attempt should lock the account
        await increment_failed_login_attempts(db_session, test_user)
        await db_session.refresh(test_user)

        assert test_user.locked_until is not None
        assert test_user.is_locked is True

    async def test_reset_failed_login_attempts(self, db_session, test_user):
        """Test resetting failed login attempts."""
        # Set some failed attempts
        test_user.failed_login_attempts = 3
        test_user.last_failed_login = datetime.utcnow()
        test_user.locked_until = datetime.utcnow() + timedelta(minutes=30)
        await db_session.commit()

        # Reset attempts
        await reset_failed_login_attempts(db_session, test_user)
        await db_session.refresh(test_user)

        assert test_user.failed_login_attempts == 0
        assert test_user.last_failed_login is None
        assert test_user.locked_until is None
