"""
Script to create an admin user for the QA Team Portal.

Usage:
    uv run python scripts/create_admin.py
"""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path to import app modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import AsyncSessionLocal
from app.crud.user import get_user_by_email, create_user
from app.schemas.user import UserCreate
from app.models.user import UserRole
from app.core.config import settings


async def create_admin_user() -> None:
    """Create an admin user if it doesn't exist."""
    async with AsyncSessionLocal() as db:
        try:
            # Check if admin already exists
            existing_admin = await get_user_by_email(db, settings.FIRST_SUPERUSER_EMAIL)

            if existing_admin:
                print(f"✓ Admin user already exists: {settings.FIRST_SUPERUSER_EMAIL}")
                return

            # Create admin user
            admin_data = UserCreate(
                email=settings.FIRST_SUPERUSER_EMAIL,
                full_name="QA Portal Administrator",
                password=settings.FIRST_SUPERUSER_PASSWORD,
                role=UserRole.ADMIN,
            )

            admin_user = await create_user(db, admin_data)

            print("=" * 60)
            print("✓ Admin user created successfully!")
            print("=" * 60)
            print(f"Email: {admin_user.email}")
            print(f"Role: {admin_user.role.value}")
            print(f"Status: {admin_user.status.value}")
            print("=" * 60)
            print("\nIMPORTANT: Change the default password immediately!")
            print(f"Login at: http://localhost:8000{settings.API_V1_STR}/auth/login")
            print("=" * 60)

        except Exception as e:
            print(f"✗ Error creating admin user: {e}")
            raise


async def main() -> None:
    """Main entry point."""
    print("Creating admin user...")
    print(f"Environment: {settings.ENVIRONMENT}")
    print(f"Database: {settings.DATABASE_URL}")
    print()

    await create_admin_user()


if __name__ == "__main__":
    asyncio.run(main())
