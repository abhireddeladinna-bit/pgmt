#!/usr/bin/env python3
"""
Database Helper Tool - View and manage PGMT PostgreSQL database
"""

import os
import sys
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime
from tabulate import tabulate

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
            print("   Expected: postgresql://user:password@host:port/database")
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

def show_users():
    """Display all users"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute("""
            SELECT id, name, phone, aadhar, is_admin, created_at FROM users
            ORDER BY id
        """)
        rows = cursor.fetchall()
        
        if not rows:
            print("📭 No users found")
            return
        
        headers = ["ID", "Name", "Phone", "Aadhar", "Role", "Created"]
        data = []
        for row in rows:
            role = "✅ Admin" if row['is_admin'] else "👥 Tenant"
            aadhar = f"****{row['aadhar'][-4:]}" if row['aadhar'] else "N/A"
            created = row['created_at'].date() if row['created_at'] else "N/A"
            data.append([row['id'], row['name'], row['phone'], aadhar, role, created])
        
        print("\n👥 USERS TABLE")
        print(tabulate(data, headers=headers, tablefmt="grid"))
        print(f"Total: {len(rows)} users\n")
    finally:
        conn.close()

def show_meals():
    """Display all meals"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute("""
            SELECT id, user_id, meal_type, date, is_eating, veg_non_veg, created_at 
            FROM meals 
            ORDER BY created_at DESC LIMIT 50
        """)
        rows = cursor.fetchall()
        
        if not rows:
            print("📭 No meals found")
            return
        
        headers = ["ID", "User", "Type", "Date", "Eating", "Pref", "Created"]
        data = []
        for row in rows:
            eating = "✅ Yes" if row['is_eating'] else "❌ No"
            pref = row['veg_non_veg'].capitalize() if row['veg_non_veg'] else "N/A"
            data.append([
                row['id'],
                row['user_id'],
                row['meal_type'].capitalize(),
                row['date'],
                eating,
                pref,
                row['created_at'].date()
            ])
        
        print("\n🍽️  MEALS TABLE (Recent)")
        print(tabulate(data, headers=headers, tablefmt="grid"))
        print(f"Total showing: {len(rows)}\n")
    finally:
        conn.close()

def show_requests():
    """Display all service requests"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute("""
            SELECT id, user_id, issue, status, created_at, resolved_at 
            FROM service_requests 
            ORDER BY id DESC
        """)
        rows = cursor.fetchall()
        
        if not rows:
            print("📭 No requests found")
            return
        
        headers = ["ID", "User", "Issue", "Status", "Created", "Resolved"]
        data = []
        for row in rows:
            issue = row['issue'][:30] + "..." if len(row['issue']) > 30 else row['issue']
            resolved = row['resolved_at'].date() if row['resolved_at'] else "Pending"
            data.append([
                row['id'],
                row['user_id'],
                issue,
                row['status'],
                row['created_at'].date() if row['created_at'] else "N/A",
                resolved
            ])
        
        print("\n🔧 SERVICE REQUESTS TABLE")
        print(tabulate(data, headers=headers, tablefmt="grid"))
        print(f"Total: {len(rows)} requests\n")
    finally:
        conn.close()

def show_stats():
    """Show database statistics"""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # User stats
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM users WHERE is_admin = true")
        admin_count = cursor.fetchone()[0]
        
        # Meal stats
        cursor.execute("SELECT COUNT(*) FROM meals")
        meal_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM meals WHERE is_eating = true")
        eating_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM meals WHERE veg_non_veg = 'veg' AND is_eating = true")
        veg_count = cursor.fetchone()[0]
        
        # Request stats
        cursor.execute("SELECT COUNT(*) FROM service_requests")
        request_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM service_requests WHERE status = 'Pending'")
        pending_count = cursor.fetchone()[0]
        
        print("\n📊 DATABASE STATISTICS")
        print(f"  👥 Users: {user_count} (Admins: {admin_count})")
        print(f"  🍽️  Meal Records: {meal_count}")
        print(f"     └─ Eating: {eating_count} (Veg: {veg_count})")
        print(f"  🔧 Service Requests: {request_count}")
        print(f"     └─ Pending: {pending_count}\n")
    finally:
        conn.close()

def show_schema():
    """Display database schema"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        # Get all tables
        cursor.execute("""
            SELECT table_name FROM information_schema.tables 
            WHERE table_schema = 'public' ORDER BY table_name
        """)
        tables = cursor.fetchall()
        
        print("\n📋 DATABASE SCHEMA\n")
        
        for table in tables:
            table_name = table['table_name']
            cursor.execute(f"""
                SELECT column_name, data_type, is_nullable
                FROM information_schema.columns
                WHERE table_name = '{table_name}' ORDER BY ordinal_position
            """)
            columns = cursor.fetchall()
            
            print(f"📌 {table_name.upper()}")
            
            headers = ["Column", "Type", "Nullable"]
            data = []
            for col in columns:
                nullable = "✅" if col['is_nullable'] == 'YES' else "❌"
                data.append([col['column_name'], col['data_type'], nullable])
            
            print(tabulate(data, headers=headers, tablefmt="grid"))
            print()
    finally:
        conn.close()

def count_today_meals():
    """Count today's meals by type"""
    from datetime import date
    today = date.today().isoformat()
    
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        for meal_type in ["breakfast", "lunch", "dinner"]:
            cursor.execute(
                "SELECT COUNT(*) FROM meals WHERE date = %s AND meal_type = %s AND is_eating = true",
                (today, meal_type)
            )
            count = cursor.fetchone()[0]
            
            cursor.execute(
                "SELECT COUNT(*) FROM meals WHERE date = %s AND meal_type = %s AND is_eating = true AND veg_non_veg = %s",
                (today, meal_type, 'veg')
            )
            veg_count = cursor.fetchone()[0]
            
            print(f"  {meal_type.capitalize()}: {count} (Veg: {veg_count})")
    finally:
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
