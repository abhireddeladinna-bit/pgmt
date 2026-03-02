#!/usr/bin/env python3
"""
User Management CLI - Create and manage users easily
"""

import sqlite3
import sys
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent / "pgmt.db"

def connect_db():
    """Connect to database"""
    if not DB_PATH.exists():
        print(f"❌ Database not found at {DB_PATH}")
        sys.exit(1)
    return sqlite3.connect(DB_PATH)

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
    
    conn = connect_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "INSERT INTO users (name, phone, aadhar, is_admin, created_at) VALUES (?, ?, ?, ?, ?)",
            (name, phone, aadhar, is_admin, datetime.utcnow())
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        
        print(f"✅ User created successfully!")
        print(f"   ID: {user_id}")
        print(f"   Name: {name}")
        print(f"   Phone: {phone}")
        print(f"   Aadhar: ****{aadhar[-4:]}")
        print(f"   Role: {'Admin' if is_admin else 'Tenant'}")
        return True
    
    except sqlite3.IntegrityError as e:
        conn.close()
        if "phone" in str(e):
            print(f"❌ Phone {phone} already exists!")
        elif "aadhar" in str(e):
            print(f"❌ Aadhar {aadhar} already exists!")
        else:
            print(f"❌ Error: {e}")
        return False
    except Exception as e:
        conn.close()
        print(f"❌ Error: {e}")
        return False

def list_users():
    """List all users"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, phone, aadhar, is_admin, created_at FROM users ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("📭 No users found")
        return
    
    print("\n👥 ALL USERS:\n")
    print(f"{'ID':<4} {'Name':<15} {'Phone':<12} {'Aadhar':<12} {'Role':<10} {'Created':<19}")
    print("─" * 80)
    
    for row in rows:
        user_id, name, phone, aadhar, is_admin, created_at = row
        role = "Admin ⭐" if is_admin else "Tenant"
        aadhar_masked = f"****{aadhar[-4:]}"
        created_short = created_at[:19] if created_at else "N/A"
        print(f"{user_id:<4} {name:<15} {phone:<12} {aadhar_masked:<12} {role:<10} {created_short:<19}")

def delete_user(user_id):
    """Delete a user"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # Check if user exists
    cursor.execute("SELECT name FROM users WHERE id = ?", (user_id,))
    result = cursor.fetchone()
    
    if not result:
        print(f"❌ User ID {user_id} not found")
        conn.close()
        return False
    
    user_name = result[0]
    
    try:
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
        conn.close()
        
        print(f"✅ User deleted!")
        print(f"   ID: {user_id}")
        print(f"   Name: {user_name}")
        return True
    except Exception as e:
        conn.close()
        print(f"❌ Error: {e}")
        return False

def make_admin(user_id):
    """Make a user admin"""
    conn = connect_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT name, is_admin FROM users WHERE id = ?", (user_id,))
    result = cursor.fetchone()
    
    if not result:
        print(f"❌ User ID {user_id} not found")
        conn.close()
        return False
    
    name, is_admin = result
    
    if is_admin:
        print(f"ℹ️  {name} is already an admin")
        conn.close()
        return True
    
    try:
        cursor.execute("UPDATE users SET is_admin = 1 WHERE id = ?", (user_id,))
        conn.commit()
        conn.close()
        
        print(f"✅ {name} is now an admin!")
        return True
    except Exception as e:
        conn.close()
        print(f"❌ Error: {e}")
        return False

def help_menu():
    """Show help"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║                    USER MANAGEMENT CLI                         ║
╚════════════════════════════════════════════════════════════════╝

Usage: python usermanager.py [command] [options]

Commands:

  create <phone> <name> <aadhar> [--admin]
    Create a new user
    Example: python usermanager.py create 9876543210 "John Doe" 123456789012
    Example: python usermanager.py create 9876543210 "Admin User" 123456789012 --admin

  list
    Show all users
    Example: python usermanager.py list

  delete <user_id>
    Delete a user
    Example: python usermanager.py delete 5

  admin <user_id>
    Make a user admin
    Example: python usermanager.py admin 3

  help
    Show this help menu

Interactive Mode (no arguments):
  Run: python usermanager.py
  Will prompt you for user information interactively

Requirements:
  - Phone: 10 digits
  - Aadhar: 12 digits
  - Name: Any string
  - Must be unique (phone & aadhar)
""")

def interactive_mode():
    """Interactive menu"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║                  USER MANAGEMENT - INTERACTIVE                 ║
╚════════════════════════════════════════════════════════════════╝

What would you like to do?

1. Create new user
2. List all users
3. Delete user
4. Make user admin
5. Exit

Choose (1-5): """, end="")
    
    choice = input().strip()
    
    if choice == "1":
        print("\n📝 CREATE NEW USER")
        phone = input("Phone (10 digits): ").strip()
        name = input("Name: ").strip()
        aadhar = input("Aadhar (12 digits): ").strip()
        
        admin_choice = input("Make admin? (y/n) [n]: ").strip().lower()
        is_admin = admin_choice == 'y'
        
        create_user(phone, name, aadhar, is_admin)
    
    elif choice == "2":
        list_users()
    
    elif choice == "3":
        list_users()
        user_id = input("\n❌ Delete user ID: ").strip()
        if user_id.isdigit():
            delete_user(int(user_id))
        else:
            print("❌ Invalid user ID")
    
    elif choice == "4":
        list_users()
        user_id = input("\n⭐ Make admin - user ID: ").strip()
        if user_id.isdigit():
            make_admin(int(user_id))
        else:
            print("❌ Invalid user ID")
    
    elif choice == "5":
        print("👋 Goodbye!")
        return
    
    else:
        print("❌ Invalid choice")
    
    print("\nPress Enter to continue...", end="")
    input()
    interactive_mode()

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        interactive_mode()
        return
    
    command = sys.argv[1].lower()
    
    if command == "create":
        if len(sys.argv) < 5:
            print("❌ Usage: python usermanager.py create <phone> <name> <aadhar> [--admin]")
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
            print("❌ Usage: python usermanager.py delete <user_id>")
            sys.exit(1)
        
        user_id = int(sys.argv[2])
        delete_user(user_id)
    
    elif command == "admin":
        if len(sys.argv) < 3:
            print("❌ Usage: python usermanager.py admin <user_id>")
            sys.exit(1)
        
        user_id = int(sys.argv[2])
        make_admin(user_id)
    
    elif command == "help":
        help_menu()
    
    else:
        print(f"❌ Unknown command: {command}")
        print("Run: python usermanager.py help")

if __name__ == "__main__":
    main()
