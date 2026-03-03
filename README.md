# PGMT - PG Management Tool

A PWA for managing hostels with meal tracking, service requests, and admin dashboard.

## 🚀 Quick Start

**Prerequisites:**
- Backend: Python 3.13+, PostgreSQL (Render free tier)
- Frontend: Node.js 16+

**Backend Setup:**
```bash
cd backend
# Create .env with DATABASE_URL (see POSTGRESQL_SETUP.md)
pip install -r requirements.txt
python init_db.py
python -m uvicorn main:app --reload
```
→ `http://localhost:8000`

**Frontend:**
```bash
cd frontend
npm install && npm start
```
→ `http://localhost:3000`

## 📱 Login (Phone Only)

| Role | Phone | Access |
|------|-------|--------|
| Admin | 9999999999 | Admin Panel |
| User | 8765432109 | Home, Meals, Issues, Perks |
| User | 5555555555 | Home, Meals, Issues, Perks |

## ✨ Features

**Tenants:**
- Track meal preferences (Breakfast, Lunch, Dinner)
- Report service issues
- View perks & discounts
- Manage profile

**Admin:**
- View meal summaries
- Manage service requests
- Monitor occupancy

## 🛠️ Tech Stack

React 18 + TypeScript + Ant Design | FastAPI + SQLAlchemy | **PostgreSQL** (Render)

## 📁 Project Structure

```
pgmt/
├── frontend/        # React TypeScript app
│   ├── src/pages/   # Login, Home, Meals, Admin, Profile, etc.
│   └── public/      # PWA manifest & icons
├── backend/         # FastAPI server
│   ├── main.py      # API endpoints
│   └── pgmt.db      # SQLite database
└── README.md
```

## 🗄️ Database Tools

```bash
# Setup PostgreSQL (see POSTGRESQL_SETUP.md)
cd backend
# Set DATABASE_URL in .env
python init_db.py  # Create tables & admin user

# Run SQL queries
python query.py "SELECT * FROM users"

# Web database UI
python db_ui.py  # → http://localhost:5000

# Manage users
python usermanager.py

# Database info
python dbhelper.py stats
```

PostgreSQL is hosted on **Render Free Tier** (~$5/month)

## 📦 Database Schema

- **users:** id, name, phone, aadhar, is_admin, created_at
- **meals:** id, user_id, meal_type, date, is_eating, veg_non_veg, created_at
- **service_requests:** id, user_id, issue, status, created_at, resolved_at

## 🌐 Deployment

**Frontend:** Vercel  
**Backend:** Render  

Push to GitHub → Connect to Vercel/Render → Set env vars → Done!

---

**PGMT v1.0 | Built for Bengaluru Hostels**
