import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.core.security import get_password_hash
from app.models.user import User
import uuid

async def create_admin():
    engine = create_async_engine(settings.DATABASE_URL)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    async with async_session() as session:
        # Check if admin exists
        from sqlalchemy import select
        result = await session.execute(select(User).where(User.email == "admin@evoketech.com"))
        existing_user = result.scalar_one_or_none()
        
        if existing_user:
            print("Admin user already exists!")
            print(f"Email: admin@evoketech.com")
            return
        
        # Create admin user with simpler password
        password = "Admin@123456"
        admin = User(
            id=uuid.uuid4(),
            email="admin@evoketech.com",
            full_name="QA Portal Administrator",
            hashed_password=get_password_hash(password),
            role="admin",
            is_active=True,
            failed_login_attempts=0
        )
        
        session.add(admin)
        await session.commit()
        
        print("✓ Admin user created successfully!")
        print(f"Email: admin@evoketech.com")
        print(f"Password: {password}")
        print("\nYou can now log in with these credentials.")

if __name__ == "__main__":
    asyncio.run(create_admin())
