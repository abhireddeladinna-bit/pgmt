#!/usr/bin/env python3
"""
User Management CLI - Create and manage users easily for PostgreSQL
"""

import os
import sys
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

load_dotenv()

def get_connection():
    """Connect to PostgreSQL database"""
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("❌ DATABASE_URL not found in .env file")
        print("   Example: postgresql://user:password@host:port/pgmt")
        sys.exit(1)
    
    # Handle psycopg2 URL format compatibility
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)
    
    try:
        # Parse PostgreSQL URL
        import re
        match = re.match(r'postgresql://([^:]+):([^@]+)@([^:]+):(\d+)/(.+)', db_url)
        if not match:
            print("❌ Invalid DATABASE_URL format")
            sys.exit(1)
        
        user, password, host, port, database = match.groups()
        conn = psycopg2.connect(
            dbname=database,
            user=user,
            password=password,
            host=host,
            port=int(port)
        )
        return conn
    except psycopg2.Error as e:
        print(f"❌ Connection failed: {e}")
        sys.exit(1)

def create_user(phone, name, aadhar, is_admin=False):
    """Create a new user"""
    if not phone or not name or not aadhar:
        print("❌ Phone, name, and aadhar are required")
        return False
    
    if len(phone) != 10 or not phone.isdigit():
        print("❌ Phone must be exactly 10 digits")
        return False
    
    if len(aadhar) != 12 or not aadhar.isdigit():
        print("❌ Aadhar must be exactly 12 digits")
        return False
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "INSERT INTO users (name, phone, aadhar, is_admin, created_at) VALUES (%s, %s, %s, %s, %s)",
            (name, phone, aadhar, is_admin, datetime.utcnow())
        )
        conn.commit()
        print(f"✅ User created successfully!")
        print(f"   Name: {name}")
        print(f"   Phone: {phone}")
        print(f"   Role: {'Admin' if is_admin else 'Tenant'}")
        return True
    except psycopg2.IntegrityError:
        print("❌ Phone or Aadhar already exists")
        return False
    except psycopg2.Error as e:
        print(f"❌ Error: {e}")
        return False
    finally:
        conn.close()

def delete_user(user_id):
    """Delete a user and their data"""
    response = input(f"⚠️  Delete user {user_id}? (type 'YES' to confirm): ")
    if response != "YES":
        print("❌ Cancelled")
        return False
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Delete related data
        cursor.execute("DELETE FROM meals WHERE user_id = %s", (user_id,))
        cursor.execute("DELETE FROM service_requests WHERE user_id = %s", (user_id,))
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        conn.commit()
        print(f"✅ User {user_id} and all related data deleted")
        return True
    except psycopg2.Error as e:
        print(f"❌ Error: {e}")
        return False
    finally:
        conn.close()

def list_users():
    """Display all users"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute("SELECT id, name, phone, is_admin, created_at FROM users ORDER BY id")
        users = cursor.fetchall()
        
        if not users:
            print("📭 No users found")
            return
        
        print("\n👥 ALL USERS:")
        for user in users:
            role = "👤 Admin" if user['is_admin'] else "👥 Tenant"
            created = user['created_at'].date() if user['created_at'] else "N/A"
            print(f"  [{user['id']}] {role} {user['name']} - {user['phone']} ({created})")
        
        print(f"\nTotal: {len(users)} users\n")
    finally:
        conn.close()

def show_menu():
    """Display interactive menu"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║              USER MANAGEMENT - PostgreSQL Database              ║
╚════════════════════════════════════════════════════════════════╝

Commands:
  1) Create new user
  2) List all users
  3) Delete user
  4) Exit

""")

def main():
    """Main interactive menu"""
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        if command == "create":
            if len(sys.argv) < 5:
                print("Usage: python usermanager.py create <phone> <name> <aadhar> [--admin]")
                sys.exit(1)
            phone = sys.argv[2]
            name = sys.argv[3]
            aadhar = sys.argv[4]
            is_admin = "--admin" in sys.argv
            create_user(phone, name, aadhar, is_admin)
        elif command == "list":
            list_users()
        elif command == "delete":
            if len(sys.argv) < 3:
                print("Usage: python usermanager.py delete <user_id>")
                sys.exit(1)
            delete_user(int(sys.argv[2]))
        else:
            print(f"Unknown command: {command}")
            print("Available: create, list, delete")
        return
    
    # Interactive mode
    while True:
        show_menu()
        choice = input("Enter command (1-4): ").strip()
        
        if choice == '1':
            print("\n➕ CREATE NEW USER")
            phone = input("Phone (10 digits): ").strip()
            name = input("Name: ").strip()
            aadhar = input("Aadhar (12 digits): ").strip()
            admin_input = input("Is Admin? (yes/no, default: no): ").strip().lower()
            is_admin = admin_input in ['yes', 'y']
            
            create_user(phone, name, aadhar, is_admin)
            
        elif choice == '2':
            list_users()
            
        elif choice == '3':
            list_users()
            user_id = input("Enter user ID to delete: ").strip()
            try:
                delete_user(int(user_id))
            except ValueError:
                print("❌ Invalid user ID")
                
        elif choice == '4':
            print("Goodbye! 👋\n")
            break
        else:
            print("❌ Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
