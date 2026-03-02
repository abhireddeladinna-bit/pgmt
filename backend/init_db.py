#!/usr/bin/env python3
"""
PGMT Admin Initialization Script
Run this after starting the backend to create default admin user
"""

import sqlite3
from datetime import datetime
import os

def init_admin():
    db_path = 'pgmt.db'
    
    # Create database if it doesn't exist
    if not os.path.exists(db_path):
        print("📄 Creating database...")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Check if admin exists
        cursor.execute("SELECT * FROM users WHERE phone = '9999999999'")
        admin = cursor.fetchone()
        
        if not admin:
            # Create admin user
            cursor.execute("""
                INSERT INTO users (name, phone, aadhar, is_admin, created_at)
                VALUES (?, ?, ?, ?, ?)
            """, ('Admin', '9999999999', '123456789012', 1, datetime.utcnow().isoformat()))
            conn.commit()
            print("✅ Admin user created successfully!")
            print("   Phone: 9999999999")
            print("   Name: Admin")
            print("   Aadhar: 123456789012")
        else:
            print("✅ Admin user already exists!")
        
        # List all users
        cursor.execute("SELECT id, name, phone, is_admin FROM users")
        users = cursor.fetchall()
        if users:
            print("\n📋 Current Users:")
            for user in users:
                role = "👤 Admin" if user[3] else "👥 Tenant"
                print(f"  {role} - {user[1]} ({user[2]})")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        conn.close()
    
    print("\n✅ Database ready!")

if __name__ == "__main__":
    init_admin()
