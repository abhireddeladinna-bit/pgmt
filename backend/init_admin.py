#!/bin/bash
# Initialize admin user in database
# Run this after backend starts for the first time

import sqlite3
from datetime import datetime

# Connect to database
conn = sqlite3.connect('pgmt.db')
cursor = conn.cursor()

# Check if admin exists
cursor.execute("SELECT * FROM users WHERE phone = '9999999999'")
admin = cursor.fetchone()

if not admin:
    # Create admin user
    cursor.execute("""
        INSERT INTO users (name, phone, aadhar, is_admin, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, ('Admin', '9999999999', '123456789012', True, datetime.utcnow()))
    conn.commit()
    print("✅ Admin user created successfully!")
    print("Phone: 9999999999")
    print("Name: Admin")
    print("Aadhar: 123456789012")
else:
    print("✅ Admin user already exists!")

# List all users
cursor.execute("SELECT id, name, phone, is_admin FROM users")
users = cursor.fetchall()
print("\n📋 Current Users:")
for user in users:
    print(f"  - ID: {user[0]}, Name: {user[1]}, Phone: {user[2]}, Admin: {user[3]}")

conn.close()
print("\n✅ Database initialized!")
