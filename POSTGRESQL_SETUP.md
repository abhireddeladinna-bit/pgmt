# PostgreSQL Setup Guide for PGMT

PGMT has been migrated from SQLite to **Render Free PostgreSQL Database** for better scalability and production readiness.

## Step 1: Create Free PostgreSQL Database on Render

1. Go to [render.com](https://render.com)
2. Sign up/Login with GitHub
3. Click **"New"** → **"PostgreSQL"**
4. **Configuration:**
   - Name: `pgmt-db` (or any name)
   - Database: `pgmt`
   - Region: Choose closest to you
   - Pricing Plan: **Free** (0.07 credits/hour, ~$5/month)
5. Click **"Create Database"**
6. **Wait ~2 minutes** for database to be ready
7. Copy the **Internal Database URL** (you'll need this)

## Step 2: Setup Backend Environment

### Option A: Local Development

1. **Install PostgreSQL client tools** (if not already installed):
   ```bash
   # Windows (via Chocolatey)
   choco install postgresql
   
   # Or download from: https://www.postgresql.org/download/
   ```

2. **Update requirements.txt** (already done):
   ```
   psycopg2-binary==2.9.9
   python-dotenv==1.0.0
   ```

3. **Install Python dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Create `.env` file in backend folder:**
   ```bash
   cd backend
   ```
   
   Create file named `.env` with:
   ```
   DATABASE_URL=postgresql://username:password@host:port/pgmt
   ```
   
   Replace with your Render database URL from Step 1.

5. **Initialize database:**
   ```bash
   python init_db.py
   ```
   
   Expected output:
   ```
   ✅ Database tables created!
   ✅ Admin user created successfully!
   ✅ Database ready!
   ```

6. **Start backend:**
   ```bash
   python -m uvicorn main:app --reload
   ```
   
   Should see:
   ```
   Uvicorn running on http://127.0.0.1:8000
   ```

### Option B: Direct Database Tools

**Test connection:**
```bash
# Using psql command line (install PostgreSQL first)
psql -U <username> -h <host> -p <port> -d pgmt
```

**Run queries:**
```bash
python backend/query.py "SELECT * FROM users"
```

**View database UI:**
```bash
python backend/db_ui.py  # http://localhost:5000
```

## Step 3: Database URL Format

Your Render database URL looks like:
```
postgresql://pgmt_user:abc123def456@dpg-xxxxx.render.internal:5432/pgmt
```

**Keep this safe!** This is your database connection string.

## Step 4: Verify Everything Works

```bash
# Check admin user was created
python backend/query.py "SELECT * FROM users"

# Should show:
# ✅ 1 row(s) returned with admin user

# Check database stats
python backend/dbhelper.py stats

# Manage users
python backend/usermanager.py list
```

## Database Tools Reference

```bash
# Run SQL queries directly
python query.py "SELECT * FROM users"
python query.py "SELECT COUNT(*) FROM meals"

# View database in web UI
python db_ui.py  # Opens http://localhost:5000

# Manage users interactively
python usermanager.py

# View database stats and schema
python dbhelper.py stats
python dbhelper.py schema
python dbhelper.py users
python dbhelper.py meals
```

## Deployment to Render (Backend)

1. **Push code to GitHub** with `.env.example` file
2. Go to **Render Dashboard**
3. Click **"New"** → **"Web Service"**
4. **Connect GitHub repo**
5. **Configuration:**
   - Name: `pgmt-api`
   - Runtime: Python 3.11
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. **Environment Variables:**
   - Add from Render PostgreSQL dashboard:
     ```
     DATABASE_URL = postgresql://...
     ```
7. Click **"Create Web Service"**
8. **Get your API URL:** `https://pgmt-api.onrender.com`

## Deployment to Vercel (Frontend)

1. **Create `vercel.json`** in frontend folder:
   ```json
   {
     "env": {
       "REACT_APP_API_URL": "@api_url"
     }
   }
   ```

2. **Deploy:**
   - Go to [vercel.com](https://vercel.com)
   - Connect GitHub repo
   - Add Environment Variable:
     ```
     REACT_APP_API_URL = https://pgmt-api.onrender.com
     ```
   - Deploy!

3. **Access your app:** `https://pgmt.vercel.app`

## Troubleshooting

### Connection Error: "Can't connect to database"
- Check DATABASE_URL in `.env` file
- Ensure Render database is running (check dashboard)
- Verify IP whitelist allows connections (Render should auto-allow)

### "No such module: psycopg2"
```bash
pip install psycopg2-binary==2.9.9
```

### "psycopg2.OperationalError: server closed the connection unexpectedly"
- Database might be restarting
- Wait a moment and retry
- Check Render dashboard for status

### Forgot database URL?
1. Go to [render.com](https://render.com)
2. Click on your PostgreSQL database
3. Copy **Internal Database URL**

## Free Tier Limits

- **Storage:** 1 GB (plenty for a hobby project)
- **Compute:** Shared CPU (sufficient for low traffic)
- **Connections:** 20 concurrent connections
- **Cost:** ~$5/month if left running 24/7

> 💡 **Tip:** Render free tier databases pause after 7 days of inactivity. Just visit your app to wake them up!

## Important Files

- `.env.example` - Example environment variables (check in)
- `.env` - Your actual database URL (DON'T check in)
- `init_db.py` - Initialize database with tables
- `query.py` - Run SQL queries
- `dbhelper.py` - View database stats
- `usermanager.py` - Manage users

---

**You're all set!** 🎉 Your PGMT app is now using PostgreSQL instead of SQLite.
