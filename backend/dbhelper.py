#!/usr/bin/env python3
"""
Database Helper Tool - View and manage PGMT database
"""

import sqlite3
import sys
from datetime import datetime
from pathlib import Path
from tabulate import tabulate

DB_PATH = Path(__file__).parent / "pgmt.db"

def connect_db():
    """Connect to SQLite database"""
    if not DB_PATH.exists():
        print(f"❌ Database not found at {DB_PATH}")
        sys.exit(1)
    return sqlite3.connect(DB_PATH)

def get_table_schema(conn, table_name):
    """Get table structure"""
    cursor = conn.cursor()
    cursor.execute(f"PRAGMA table_info({table_name})")
    return cursor.fetchall()

def list_tables():
    """List all tables in database"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    conn.close()
    return [t[0] for t in tables]

def show_users():
    """Display all users"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, phone, aadhar, is_admin, created_at FROM users")
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("📭 No users found")
        return
    
    headers = ["ID", "Name", "Phone", "Aadhar", "Admin", "Created"]
    data = []
    for row in rows:
        data.append([
            row[0],
            row[1],
            row[2],
            f"****{row[3][-4:]}",  # Mask aadhar
            "✅ Yes" if row[4] else "❌ No",
            row[5][:19] if row[5] else "N/A"
        ])
    
    print("\n👥 USERS TABLE")
    print(tabulate(data, headers=headers, tablefmt="grid"))
    print(f"Total: {len(rows)} users\n")

def show_meals():
    """Display all meals"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, user_id, meal_type, date, is_eating, veg_non_veg, created_at FROM meals ORDER BY date DESC, id DESC")
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("📭 No meals found")
        return
    
    headers = ["ID", "User ID", "Type", "Date", "Eating", "Type", "Created"]
    data = []
    for row in rows:
        data.append([
            row[0],
            row[1],
            row[2].capitalize(),
            row[3],
            "✅ Yes" if row[4] else "❌ No",
            row[5].capitalize() if row[5] else "N/A",
            row[6][:19] if row[6] else "N/A"
        ])
    
    print("\n🍽️  MEALS TABLE")
    print(tabulate(data[:50], headers=headers, tablefmt="grid"))  # Show last 50
    if len(rows) > 50:
        print(f"... and {len(rows) - 50} more records")
    print(f"Total: {len(rows)} meals\n")

def show_requests():
    """Display all service requests"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, user_id, issue, status, created_at, resolved_at FROM service_requests ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("📭 No requests found")
        return
    
    headers = ["ID", "User ID", "Issue", "Status", "Created", "Resolved"]
    data = []
    for row in rows:
        data.append([
            row[0],
            row[1],
            row[2][:30] + "..." if len(row[2]) > 30 else row[2],
            row[3],
            row[4][:19] if row[4] else "N/A",
            row[5][:19] if row[5] else "Pending"
        ])
    
    print("\n🔧 SERVICE REQUESTS TABLE")
    print(tabulate(data, headers=headers, tablefmt="grid"))
    print(f"Total: {len(rows)} requests\n")

def show_stats():
    """Show database statistics"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # User stats
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM users WHERE is_admin = 1")
    admin_count = cursor.fetchone()[0]
    
    # Meal stats
    cursor.execute("SELECT COUNT(*) FROM meals")
    meal_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM meals WHERE is_eating = 1")
    eating_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM meals WHERE veg_non_veg = 'veg' AND is_eating = 1")
    veg_count = cursor.fetchone()[0]
    
    # Request stats
    cursor.execute("SELECT COUNT(*) FROM service_requests")
    request_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM service_requests WHERE status = 'Pending'")
    pending_count = cursor.fetchone()[0]
    
    conn.close()
    
    print("\n📊 DATABASE STATISTICS")
    print(f"  👥 Users: {user_count} (Admins: {admin_count})")
    print(f"  🍽️  Meal Records: {meal_count}")
    print(f"     └─ Eating: {eating_count} (Veg: {veg_count})")
    print(f"  🔧 Service Requests: {request_count}")
    print(f"     └─ Pending: {pending_count}\n")

def show_schema():
    """Display database schema"""
    conn = connect_db()
    
    tables = list_tables()
    print("\n📋 DATABASE SCHEMA\n")
    
    for table in tables:
        schema = get_table_schema(conn, table)
        print(f"📌 {table.upper()}")
        
        headers = ["Column", "Type", "NotNull", "Default", "PK"]
        data = []
        for col in schema:
            data.append([
                col[1],
                col[2],
                "✅" if col[3] else "❌",
                col[4] if col[4] else "-",
                "🔑" if col[5] else "-"
            ])
        
        print(tabulate(data, headers=headers, tablefmt="grid"))
        print()
    
    conn.close()

def count_today_meals():
    """Count today's meals by type"""
    from datetime import date
    today = date.today().isoformat()
    
    conn = connect_db()
    cursor = conn.cursor()
    
    for meal_type in ["breakfast", "lunch", "dinner"]:
        cursor.execute(
            "SELECT COUNT(*) FROM meals WHERE date = ? AND meal_type = ? AND is_eating = 1",
            (today, meal_type)
        )
        count = cursor.fetchone()[0]
        
        cursor.execute(
            "SELECT COUNT(*) FROM meals WHERE date = ? AND meal_type = ? AND is_eating = 1 AND veg_non_veg = 'veg'",
            (today, meal_type)
        )
        veg_count = cursor.fetchone()[0]
        
        print(f"  {meal_type.capitalize()}: {count} (Veg: {veg_count})")
    
    conn.close()

def clear_all():
    """⚠️  WARNING: Clear all data"""
    response = input("⚠️  Are you SURE you want to delete ALL data? (type 'YES' to confirm): ")
    if response == "YES":
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM meals")
        cursor.execute("DELETE FROM service_requests")
        cursor.execute("DELETE FROM users")
        conn.commit()
        conn.close()
        print("✅ All data cleared!")
    else:
        print("❌ Cancelled")

def help_menu():
    """Show help"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║                   PGMT DATABASE HELPER TOOL                    ║
╚════════════════════════════════════════════════════════════════╝

Usage: python dbhelper.py [command]

Commands:
  users           Show all users
  meals           Show all meals (recent first)
  requests        Show all service requests
  schema          Show database schema
  stats           Show database statistics
  today           Show today's meal count
  all             Show everything
  clear           ⚠️  DELETE ALL DATA (requires confirmation)
  help            Show this help message

Examples:
  python dbhelper.py users
  python dbhelper.py stats
  python dbhelper.py all

Without arguments, shows menu.
""")

def main():
    """Main menu"""
    if len(sys.argv) < 2:
        print("""
╔════════════════════════════════════════════════════════════════╗
║                   PGMT DATABASE HELPER TOOL                    ║
╚════════════════════════════════════════════════════════════════╝

What would you like to see?

1. users    - Show all users
2. meals    - Show all meals
3. requests - Show service requests
4. schema   - Show database schema
5. stats    - Show statistics
6. today    - Today's meal count
7. all      - Show everything
8. clear    - ⚠️  Clear all data
9. help     - Show help

Run: python dbhelper.py [command]
Example: python dbhelper.py users
""")
        return
    
    command = sys.argv[1].lower()
    
    if command == "users":
        show_users()
    elif command == "meals":
        show_meals()
    elif command == "requests":
        show_requests()
    elif command == "schema":
        show_schema()
    elif command == "stats":
        show_stats()
    elif command == "today":
        print("\n📅 TODAY'S MEALS")
        count_today_meals()
    elif command == "all":
        show_stats()
        show_users()
        show_meals()
        show_requests()
    elif command == "clear":
        clear_all()
    elif command == "help":
        help_menu()
    else:
        print(f"❌ Unknown command: {command}")
        print("Run: python dbhelper.py help")

if __name__ == "__main__":
    main()
