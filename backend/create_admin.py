"""
Create a default admin user for testing.
"""
import asyncio
from app.db.session import AsyncSessionLocal
from app.models.user import User, UserRole, UserStatus
from app.core.security import get_password_hash


async def create_admin_user():
    """Create a default admin user."""
    async with AsyncSessionLocal() as db:
        from sqlalchemy import select

        # Check if admin user already exists
        result = await db.execute(select(User).where(User.email == "admin@evoketech.com"))
        existing_user = result.scalar_one_or_none()

        if existing_user:
            print(f"Admin user already exists: {existing_user.email}")
            print(f"User ID: {existing_user.id}")
            print(f"Role: {existing_user.role}")
            print(f"Status: {existing_user.status}")
            return existing_user

        # Create admin user
        admin_user = User(
            email="admin@evoketech.com",
            hashed_password=get_password_hash("admin123"),
            full_name="Admin User",
            role=UserRole.ADMIN,
            status=UserStatus.ACTIVE,
        )

        db.add(admin_user)
        await db.commit()
        await db.refresh(admin_user)

        print(f"Created admin user: {admin_user.email}")
        print(f"User ID: {admin_user.id}")
        print(f"Role: {admin_user.role}")
        print(f"Password: admin123")

        return admin_user


if __name__ == "__main__":
    asyncio.run(create_admin_user())
