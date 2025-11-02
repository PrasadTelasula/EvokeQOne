#!/usr/bin/env python3
"""
Simple script to generate a bcrypt hash for the admin password.
"""
import bcrypt

# Password to hash
password = "admin123"

# Generate salt and hash
salt = bcrypt.gensalt(rounds=12)
hashed = bcrypt.hashpw(password.encode('utf-8'), salt)

# Print the hash
print(f"Bcrypt hash for '{password}':")
print(hashed.decode('utf-8'))
