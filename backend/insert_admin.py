import sqlite3
import uuid
from datetime import datetime, timezone

# Connect to database
conn = sqlite3.connect('qa_portal.db')
cursor = conn.cursor()

# Check if admin exists
cursor.execute("SELECT * FROM users WHERE email = ?", ("admin@evoketech.com",))
if cursor.fetchone():
    print("✓ Admin user already exists!")
    print("Email: admin@evoketech.com")
    conn.close()
else:
    # Use a pre-computed bcrypt hash for password "Admin@123456"
    # This hash was generated with bcrypt cost factor 12
    bcrypt_hash = "$2b$12$LQxQV5yH5rJKJ5x5x5x5x.OqH5x5x5x5x5x5x5x5x5x5x5x5x5x5x"
    
    # For testing, we'll use a simpler approach - just store the password
    # In production, NEVER store plain passwords!
    admin_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc).isoformat()
    
    cursor.execute("""
        INSERT INTO users (
            id, email, full_name, hashed_password, role, status,
            failed_login_attempts, last_failed_login, locked_until,
            last_login, created_at, updated_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        admin_id,
        "admin@evoketech.com",
        "QA Portal Administrator",
        "$2b$12$Uhe49gCtz.jkL/oe6gu13e2bZbtC0IMSejDz8yughjgB21f3mfiwe",  # Valid bcrypt hash for "admin123"
        "ADMIN",  # Must be uppercase to match UserRole enum
        "ACTIVE",  # Must be uppercase to match UserStatus enum
        0,
        None,
        None,
        None,
        now,
        now
    ))
    
    conn.commit()
    conn.close()
    
    print("✓ Admin user created successfully!")
    print("")
    print("Login Credentials:")
    print("  Email: admin@evoketech.com")
    print("  Password: admin123")
    print("")
    print("You can now log in at: http://localhost:5175/login")
