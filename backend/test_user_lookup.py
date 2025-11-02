"""
Test user lookup by ID.
"""
import asyncio
from uuid import UUID
from app.db.session import AsyncSessionLocal
from app.crud.user import get_user_by_id
from app.core.security import decode_token


async def test_user_lookup():
    """Test looking up a user by ID from a JWT token."""

    # Test token from login
    token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIwNzBkYmM4Ni0wOWJkLTQ2NTItYTc0OS04ZmFiOWY3ZWM4YWEiLCJlbWFpbCI6ImFkbWluQGV2b2tldGVjaC5jb20iLCJyb2xlIjoiYWRtaW4iLCJleHAiOjE3NjIwNDQ4ODEsInR5cGUiOiJhY2Nlc3MifQ.-LgA5l-aYq0ctL-d9gWmlxkzrAIKsxsRonuCj7W7iH0"

    # Decode token
    print("Decoding token...")
    payload = decode_token(token)
    print(f"Payload: {payload}")

    if payload is None:
        print("ERROR: Token is invalid or expired")
        return

    # Extract user ID
    user_id_str = payload.get("sub")
    print(f"User ID string: {user_id_str}")
    print(f"User ID type: {type(user_id_str)}")

    try:
        user_id = UUID(user_id_str)
        print(f"Parsed UUID: {user_id}")
        print(f"UUID type: {type(user_id)}")
    except ValueError as e:
        print(f"ERROR: Failed to parse UUID: {e}")
        return

    # Look up user in database
    print(f"\nLooking up user with ID: {user_id}")
    async with AsyncSessionLocal() as db:
        user = await get_user_by_id(db, user_id)

        if user:
            print(f"SUCCESS: Found user:")
            print(f"  - ID: {user.id}")
            print(f"  - Email: {user.email}")
            print(f"  - Full Name: {user.full_name}")
            print(f"  - Role: {user.role}")
            print(f"  - Status: {user.status}")
            print(f"  - is_active: {user.is_active}")
        else:
            print("ERROR: User not found in database")

            # Try to list all users
            from app.crud.user import get_users
            print("\nListing all users in database:")
            all_users = await get_users(db)
            for u in all_users:
                print(f"  - {u.id} | {u.email} | {u.role}")


if __name__ == "__main__":
    asyncio.run(test_user_lookup())
