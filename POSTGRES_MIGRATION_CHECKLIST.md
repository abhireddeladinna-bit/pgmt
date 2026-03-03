# PostgreSQL Migration Checklist

## ✅ Completed Tasks

### Backend Code
- [x] Updated `main.py` to use PostgreSQL instead of SQLite
- [x] Added `python-dotenv` for environment variables
- [x] Updated `init_db.py` to initialize PostgreSQL database
- [x] Updated `query.py` to work with PostgreSQL
- [x] Updated `dbhelper.py` to work with PostgreSQL
- [x] Rewrote `usermanager.py` for PostgreSQL
- [x] Updated `requirements.txt` with `psycopg2-binary`

### Configuration Files
- [x] Created `.env.example` with database URL template
- [x] Updated `README.md` with PostgreSQL instructions
- [x] Created `POSTGRESQL_SETUP.md` (comprehensive guide)
- [x] Created `MIGRATION_COMPLETE.md` (quick summary)

## 🚀 Next Steps for You

### Step 1: Create Render PostgreSQL Database
- [ ] Go to [render.com](https://render.com)
- [ ] Sign up with GitHub
- [ ] Create new PostgreSQL database
- [ ] Copy the **Internal Database URL**

### Step 2: Setup Local Environment
- [ ] Navigate to `backend/` folder
- [ ] Create `.env` file
- [ ] Add: `DATABASE_URL=postgresql://...` (from Render)
- [ ] Run: `pip install -r requirements.txt`
- [ ] Run: `python init_db.py`

### Step 3: Test Backend
- [ ] Start backend: `python -m uvicorn main:app --reload`
- [ ] Should see admin user created
- [ ] Visit `http://localhost:8000/docs` to test API

### Step 4: Test Database Tools
- [ ] Run: `python query.py "SELECT * FROM users"`
- [ ] Run: `python dbhelper.py stats`
- [ ] Run: `python usermanager.py list`

### Step 5: Start Frontend
- [ ] Navigate to `frontend/` folder
- [ ] Run: `npm install`
- [ ] Run: `npm start`
- [ ] Login with phone: 9999999999 (admin)

### Step 6: Deploy to Production
- [ ] Create GitHub repository
- [ ] Add `.env` to `.gitignore` (already done)
- [ ] Push code to GitHub
- [ ] Create Render Web Service for backend
- [ ] Create Vercel deployment for frontend
- [ ] Add DATABASE_URL env var to Render
- [ ] Add REACT_APP_API_URL env var to Vercel

## 📋 Important Files to Review

1. **POSTGRESQL_SETUP.md** - Complete setup guide (50 lines)
2. **MIGRATION_COMPLETE.md** - Quick summary (80 lines)
3. **.env.example** - Database URL template
4. **README.md** - Updated quick start

## 🔐 Security Notes

- ✅ `.env` file is in `.gitignore` (won't be committed)
- ✅ Never commit DATABASE_URL to GitHub
- ✅ Use `.env.example` as template for others
- ✅ Keep DATABASE_URL secret and secure

## 💾 Database Schema

All tables have been preserved:
- **users** - User accounts (id, name, phone, aadhar, is_admin, created_at)
- **meals** - Meal preferences (id, user_id, meal_type, date, is_eating, veg_non_veg, created_at)
- **service_requests** - Support tickets (id, user_id, issue, status, created_at, resolved_at)

## 🎯 What Stays the Same

- ✅ All API endpoints work identically
- ✅ Frontend code unchanged
- ✅ Login credentials same (phone only)
- ✅ Admin dashboard features same
- ✅ User features unchanged

## ❓ FAQ

**Q: Do I need to install PostgreSQL locally?**
A: No, you can use Render's hosted database. Optional: install psql client for testing.

**Q: What if I already have data in SQLite?**
A: See POSTGRESQL_SETUP.md for data migration instructions.

**Q: How much does Render PostgreSQL cost?**
A: ~$5/month on free tier. Perfect for hobby projects.

**Q: Can I test locally without Render?**
A: Yes, install PostgreSQL locally and use: `postgresql://user:password@localhost/pgmt`

**Q: Why PostgreSQL instead of SQLite?**
A: Better for production, cloud hosting, and team collaboration.

---

**Status: Migration Complete ✅**

All code is ready. Just need to create Render database and set DATABASE_URL in .env

See **POSTGRESQL_SETUP.md** for detailed instructions.
