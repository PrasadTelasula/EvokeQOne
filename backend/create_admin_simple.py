import asyncio
import sqlite3
import uuid
from datetime import datetime, timezone

async def create_admin():
    conn = sqlite3.connect('qa_portal.db')
    cursor = conn.cursor()
    
    # Check if admin exists
    cursor.execute("SELECT * FROM users WHERE email = ?", ("admin@evoketech.com",))
    if cursor.fetchone():
        print("Admin user already exists!")
        print("Email: admin@evoketech.com")
        conn.close()
        return
    
    # Pre-hashed password for "Admin@123456" using bcrypt
    # This is just for testing - in production, use proper password hashing
    admin_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()
    
    # Insert admin user (password will be set to simple "admin123" for testing)
    # We'll use a simple hash for now
    import hashlib
    simple_hash = hashlib.sha256("admin123".encode()).hexdigest()
    
    cursor.execute("""
        INSERT INTO users (id, email, full_name, hashed_password, role, is_active, failed_login_attempts, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (admin_id, "admin@evoketech.com", "QA Portal Administrator", simple_hash, "admin", 1, 0, now, now))
    
    conn.commit()
    conn.close()
    
    print("✓ Admin user created successfully!")
    print("Email: admin@evoketech.com")
    print("Password: admin123")
    print("\nNote: This uses a simplified hash for testing. Replace with proper bcrypt in production.")

if __name__ == "__main__":
    asyncio.run(create_admin())
