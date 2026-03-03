#!/usr/bin/env python3
"""
SQL Query Runner - Execute queries against PGMT PostgreSQL database
"""

import os
import sys
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor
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

def run_query(sql):
    """Run SQL query and display results"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute(sql)
        
        # Check if it's a SELECT query (returns results)
        if sql.strip().upper().startswith("SELECT"):
            rows = cursor.fetchall()
            
            if not rows:
                print("📭 No results found")
                conn.close()
                return
            
            # Convert rows to list of dicts for tabulate
            data = [dict(row) for row in rows]
            
            # Get headers from first row
            headers = list(data[0].keys())
            
            # Convert data to table format
            table_data = []
            for row in data:
                table_data.append([row[header] for header in headers])
            
            print("\n📊 QUERY RESULTS:\n")
            print(tabulate(table_data, headers=headers, tablefmt="grid"))
            print(f"\n✅ {len(rows)} row(s) returned")
        
        else:
            # INSERT, UPDATE, DELETE queries
            conn.commit()
            print(f"✅ Query executed successfully!")
            print(f"   Rows affected: {cursor.rowcount}")
        
        conn.close()
    
    except psycopg2.Error as e:
        conn.close()
        print(f"❌ SQL Error: {e}")
        sys.exit(1)
    except Exception as e:
        conn.close()
        print(f"❌ Error: {e}")
        sys.exit(1)

def interactive_mode():
    """Interactive query mode"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║                   SQL QUERY RUNNER - INTERACTIVE               ║
╚════════════════════════════════════════════════════════════════╝

Enter your SQL queries below. Type 'exit' to quit.
Type 'help' for common queries.

""")
    
    while True:
        try:
            query = input("SQL> ").strip()
            
            if not query:
                continue
            
            if query.lower() == "exit":
                print("👋 Goodbye!")
                break
            
            if query.lower() == "help":
                print_help()
                continue
            
            run_query(query)
            print()
        
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

def print_help():
    """Print common queries"""
    print("""
📚 COMMON QUERIES:

Users:
  SELECT * FROM users;
  SELECT COUNT(*) as total_users FROM users;
  SELECT * FROM users WHERE is_admin = 1;

Meals:
  SELECT * FROM meals;
  SELECT * FROM meals WHERE date = '2026-03-02';
  SELECT COUNT(*) FROM meals WHERE is_eating = 1;
  SELECT * FROM meals WHERE user_id = 1;

Service Requests:
  SELECT * FROM service_requests;
  SELECT * FROM service_requests WHERE status = 'Pending';
  SELECT COUNT(*) FROM service_requests WHERE status = 'Pending';

Statistics:
  SELECT meal_type, COUNT(*) as count FROM meals GROUP BY meal_type;
  SELECT veg_non_veg, COUNT(*) FROM meals WHERE is_eating = 1 GROUP BY veg_non_veg;
  SELECT user_id, COUNT(*) as meal_count FROM meals GROUP BY user_id;

Table Structure:
  PRAGMA table_info(users);
  PRAGMA table_info(meals);
  PRAGMA table_info(service_requests);
""")

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        interactive_mode()
        return
    
    # Get query from command line
    query = " ".join(sys.argv[1:])
    run_query(query)

if __name__ == "__main__":
    main()
