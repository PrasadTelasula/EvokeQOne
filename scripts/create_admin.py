#!/usr/bin/env python3
"""
Create admin user for QA Team Portal
This script creates an admin user if one doesn't exist
"""

import asyncio
import os
import sys
from pathlib import Path

# Add backend directory to path
backend_dir = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_dir))

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.security import get_password_hash
from app.db.session import async_session_maker
from app.models.user import User


async def create_admin_user():
    """Create admin user if it doesn't exist."""

    # Get admin credentials from environment
    admin_email = os.getenv("ADMIN_EMAIL", "admin@evoketech.com")
    admin_password = os.getenv("ADMIN_PASSWORD", "admin123")
    admin_full_name = os.getenv("ADMIN_FULL_NAME", "System Administrator")

    print("=" * 50)
    print("QA Team Portal - Create Admin User")
    print("=" * 50)
    print()
    print(f"Email: {admin_email}")
    print(f"Full Name: {admin_full_name}")
    print()

    async with async_session_maker() as session:
        # Check if admin user already exists
        result = await session.execute(
            select(User).where(User.email == admin_email)
        )
        existing_user = result.scalar_one_or_none()

        if existing_user:
            print(f"Admin user with email '{admin_email}' already exists")
            print()
            response = input("Do you want to reset the password? (yes/no): ")

            if response.lower() == "yes":
                existing_user.hashed_password = get_password_hash(admin_password)
                existing_user.is_active = True
                existing_user.role = "admin"
                await session.commit()
                print()
                print("=" * 50)
                print("Admin user password reset successfully!")
                print("=" * 50)
            else:
                print("Operation cancelled")

            return

        # Create new admin user
        admin_user = User(
            email=admin_email,
            hashed_password=get_password_hash(admin_password),
            full_name=admin_full_name,
            role="admin",
            is_active=True
        )

        session.add(admin_user)
        await session.commit()
        await session.refresh(admin_user)

        print()
        print("=" * 50)
        print("Admin user created successfully!")
        print("=" * 50)
        print()
        print("Login credentials:")
        print(f"  Email: {admin_email}")
        print(f"  Password: {admin_password}")
        print()
        print("IMPORTANT: Change the password after first login!")
        print()


async def main():
    """Main function."""
    try:
        await create_admin_user()
    except Exception as e:
        print()
        print("=" * 50)
        print("Error creating admin user!")
        print("=" * 50)
        print()
        print(f"Error: {str(e)}")
        print()
        print("Make sure:")
        print("1. Database is running and initialized")
        print("2. Migrations have been applied")
        print("3. Environment variables are set correctly")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
