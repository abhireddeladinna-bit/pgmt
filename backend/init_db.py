#!/usr/bin/env python3
"""
PGMT Admin Initialization Script
Run this after starting the backend to create default admin user
"""

from datetime import datetime
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

load_dotenv()

# Database setup - PostgreSQL from Render
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/pgmt")
# Handle psycopg2 URL format compatibility
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    phone = Column(String, unique=True, index=True)
    aadhar = Column(String, unique=True, index=True)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

def init_admin():
    try:
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("✅ Database tables created!")
        
        db = SessionLocal()
        
        # Check if admin exists
        admin = db.query(User).filter(User.phone == '9999999999').first()
        
        if not admin:
            # Create admin user
            admin = User(
                name='Admin',
                phone='9999999999',
                aadhar='123456789012',
                is_admin=True,
                created_at=datetime.utcnow()
            )
            db.add(admin)
            db.commit()
            print("✅ Admin user created successfully!")
            print("   Phone: 9999999999")
            print("   Name: Admin")
            print("   Aadhar: 123456789012")
        else:
            print("✅ Admin user already exists!")
        
        # List all users
        users = db.query(User).all()
        if users:
            print("\n📋 Current Users:")
            for user in users:
                role = "👤 Admin" if user.is_admin else "👥 Tenant"
                print(f"  {role} - {user.name} ({user.phone})")
        
        print("\n✅ Database ready!")
        db.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n💡 Make sure DATABASE_URL is set in .env or as environment variable")
        print("   Example: postgresql://user:password@host:port/database")

if __name__ == "__main__":
    init_admin()
