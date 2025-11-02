"""
Authentication endpoints: login, refresh, logout, me.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.auth import LoginRequest, Token, RefreshTokenRequest, LogoutResponse
from app.schemas.user import UserResponse
from app.crud.user import authenticate_user, get_user_by_id
from app.core.security import create_access_token, create_refresh_token, decode_token
from app.core.exceptions import AccountLockedError, InvalidTokenError, AuthenticationError
from app.api.deps import get_current_active_user
from app.models.user import User
from uuid import UUID

router = APIRouter()


@router.post("/login/", response_model=Token, status_code=status.HTTP_200_OK)
async def login(login_data: LoginRequest, db: AsyncSession = Depends(get_db)) -> Token:
    """
    Login endpoint - authenticate user and return JWT tokens.

    **Security Features:**
    - Account lockout after 5 failed attempts (30 minutes)
    - Password verification using bcrypt
    - JWT tokens with short expiration (15 min access, 7 days refresh)

    Args:
        login_data: Login credentials (email and password)
        db: Database session

    Returns:
        Token: Access and refresh JWT tokens

    Raises:
        HTTPException 401: Invalid credentials
        HTTPException 423: Account locked
    """
    # Authenticate user
    user = await authenticate_user(db, login_data.email, login_data.password)

    if user is None:
        # Check if user exists and is locked
        from app.crud.user import get_user_by_email

        existing_user = await get_user_by_email(db, login_data.email)
        if existing_user and existing_user.is_locked:
            raise AccountLockedError()

        # Generic error message to prevent user enumeration
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create token payload
    token_data = {"sub": str(user.id), "email": user.email, "role": user.role.value}

    # Generate tokens
    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token({"sub": str(user.id)})

    return Token(access_token=access_token, refresh_token=refresh_token, token_type="bearer")


@router.post("/refresh/", response_model=Token, status_code=status.HTTP_200_OK)
async def refresh_token(
    refresh_data: RefreshTokenRequest, db: AsyncSession = Depends(get_db)
) -> Token:
    """
    Refresh token endpoint - exchange refresh token for new access token.

    Args:
        refresh_data: Refresh token
        db: Database session

    Returns:
        Token: New access and refresh tokens

    Raises:
        HTTPException 401: Invalid or expired refresh token
    """
    # Decode refresh token
    payload = decode_token(refresh_data.refresh_token)
    if payload is None:
        raise InvalidTokenError(detail="Invalid or expired refresh token")

    # Verify token type
    if payload.get("type") != "refresh":
        raise InvalidTokenError(detail="Invalid token type. Refresh token required.")

    # Extract user ID
    user_id_str = payload.get("sub")
    if user_id_str is None:
        raise InvalidTokenError(detail="Token missing user ID")

    try:
        user_id = UUID(user_id_str)
    except ValueError:
        raise InvalidTokenError(detail="Invalid user ID in token")

    # Get user from database
    user = await get_user_by_id(db, user_id)
    if user is None:
        raise AuthenticationError(detail="User not found")

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Inactive user")

    # Create new tokens
    token_data = {"sub": str(user.id), "email": user.email, "role": user.role.value}
    access_token = create_access_token(token_data)
    new_refresh_token = create_refresh_token({"sub": str(user.id)})

    return Token(access_token=access_token, refresh_token=new_refresh_token, token_type="bearer")


@router.post("/logout/", response_model=LogoutResponse, status_code=status.HTTP_200_OK)
async def logout(current_user: User = Depends(get_current_active_user)) -> LogoutResponse:
    """
    Logout endpoint - invalidate tokens (client-side).

    Note: JWT tokens are stateless, so logout is handled client-side by
    removing tokens. For production, consider implementing a token blacklist.

    Args:
        current_user: Current authenticated user

    Returns:
        LogoutResponse: Success message
    """
    # In a production system, you might want to:
    # 1. Add token to blacklist in Redis
    # 2. Log the logout event
    # 3. Clear any server-side session data

    return LogoutResponse(message="Successfully logged out")


@router.get("/me/", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_current_user_info(current_user: User = Depends(get_current_active_user)) -> User:
    """
    Get current authenticated user information.

    Args:
        current_user: Current authenticated user from JWT token

    Returns:
        UserResponse: Current user details (without password)
    """
    return current_user
