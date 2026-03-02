🚀 PGMT - COMPLETE DEPLOYMENT AUTOMATION GUIDE

═══════════════════════════════════════════════════════════════════════════

✅ YOUR CODE IS READY TO DEPLOY!

Project Status:
✓ Frontend: React + TypeScript + Ant Design (Ready)
✓ Backend: FastAPI + SQLite (Ready)
✓ PWA: Service Worker + Manifest (Ready)
✓ Database: 3 tables, test data populated (Ready)
✓ Git: All files committed and ready (Ready)

═══════════════════════════════════════════════════════════════════════════

AUTOMATED DEPLOYMENT (Copy & Paste)

═══════════════════════════════════════════════════════════════════════════

⚠️ BEFORE YOU START:

1. Create GitHub account (if not already): https://github.com/signup
2. Create Vercel account: https://vercel.com/signup (use GitHub login)
3. Create Render account: https://render.com/signup (use GitHub login)

═══════════════════════════════════════════════════════════════════════════

STEP 1️⃣: CREATE GITHUB REPOSITORY

1. Go to: https://github.com/new
2. Enter Repository name: pgmt
3. Description: PG Management Tool - FastAPI + React + Ant Design + TypeScript
4. Choose: Public or Private (your choice)
5. DO NOT check any initialization options
6. Click "Create repository"
7. Copy the HTTPS URL shown (looks like):
   https://github.com/YOUR_USERNAME/pgmt.git

═══════════════════════════════════════════════════════════════════════════

STEP 2️⃣: PUSH TO GITHUB

Run these commands in PowerShell (one at a time):

cd "C:\Users\Abhir\PGMT"

git remote add origin https://github.com/YOUR_USERNAME/pgmt.git

git branch -M main

git push -u origin main

When prompted:
- Username: Your GitHub username
- Password: Your GitHub Personal Access Token (NOT your password!)

How to get Personal Access Token:
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name it: pgmt-deployment
4. Select scopes: repo, workflow
5. Click "Generate token"
6. Copy the token (you won't see it again!)
7. Use as password when prompted

═══════════════════════════════════════════════════════════════════════════

STEP 3️⃣: DEPLOY FRONTEND (Vercel)

1. Go to: https://vercel.com/dashboard
2. Click "New Project"
3. Select your "pgmt" repository
4. Click "Import"
5. Configure Project:
   - Framework Preset: Create React App ✓
   - Root Directory: ./frontend ✓
   - Environment Variables:
     * Name: REACT_APP_API_URL
     * Value: https://pgmt-api.onrender.com
     * Click "Add"
6. Click "Deploy"
7. Wait 2-3 minutes for deployment
8. Copy your Vercel URL (looks like): https://pgmt-xxx.vercel.app

═══════════════════════════════════════════════════════════════════════════

STEP 4️⃣: DEPLOY BACKEND (Render)

1. Go to: https://render.com/dashboard
2. Click "New +" button
3. Select "Web Service"
4. Select "Connect repository" and choose "pgmt"
5. Fill in settings:
   - Name: pgmt-api
   - Environment: Python 3
   - Region: Choose your closest region
   - Root Directory: ./backend
   - Build Command: pip install -r requirements.txt
   - Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
6. Click "Advanced" and add Environment Variables:
   - DATABASE_URL: sqlite:///./pgmt.db
7. Choose Plan: Free ✓
8. Click "Create Web Service"
9. Wait 5-10 minutes for deployment
10. Copy your Render URL (looks like): https://pgmt-api-xxx.onrender.com

═══════════════════════════════════════════════════════════════════════════

STEP 5️⃣: UPDATE FRONTEND WITH CORRECT API URL

Once backend is deployed:

1. Go to Vercel dashboard
2. Select your "pgmt" project
3. Go to Settings → Environment Variables
4. Update REACT_APP_API_URL to your Render URL
5. Trigger redeploy:
   cd "C:\Users\Abhir\PGMT"
   git commit --allow-empty -m "Redeploy with correct API URL"
   git push origin main

═══════════════════════════════════════════════════════════════════════════

✅ TESTING YOUR LIVE APP

After both deployments complete:

1. Open: https://pgmt-xxx.vercel.app (your Vercel URL)
2. Login with:
   Phone: 9999999999
   Name: Admin
   Aadhar: 123456789012

3. Try creating a new user
4. Test meal tracker
5. Test service requests
6. Test admin dashboard

═══════════════════════════════════════════════════════════════════════════

📱 INSTALL PWA (Mobile/Desktop)

After app loads:
1. Look for "Install" button (Chrome) or three dots menu
2. Select "Install app" or "Add to Home Screen"
3. App will install like native app
4. Works offline with cached data!

═══════════════════════════════════════════════════════════════════════════

🔗 YOUR LIVE URLS (After Deployment)

Frontend: https://pgmt-[your-team].vercel.app
Backend: https://pgmt-api-[random].onrender.com
API Docs: https://pgmt-api-[random].onrender.com/docs
Database UI: Not deployed (local only)

═══════════════════════════════════════════════════════════════════════════

⚡ LOCAL TOOLS (Still Available)

These work on your machine:

# View database with UI
python backend/db_ui.py
→ Open http://localhost:5000

# Query database
python backend/query.py "SELECT * FROM users"

# Manage users
python backend/usermanager.py list
python backend/usermanager.py create 1234567890 "Name" 123456789012

# View database structure
python backend/dbhelper.py schema

═══════════════════════════════════════════════════════════════════════════

🆘 TROUBLESHOOTING

❌ "Permission denied" on git push
→ You used GitHub password instead of Personal Access Token
→ Generate token at: https://github.com/settings/tokens

❌ "Repository not found"
→ You used SSH instead of HTTPS
→ Use: git remote remove origin
→ Then: git remote add origin https://github.com/YOUR_USERNAME/pgmt.git

❌ Vercel deployment fails
→ Check that Root Directory is set to: ./frontend
→ Check Environment Variable: REACT_APP_API_URL

❌ Render deployment fails
→ Check that Root Directory is set to: ./backend
→ Check Start Command has correct format
→ Wait 10 minutes (first deploy is slow)

❌ API calls fail after deployment
→ Go to Vercel → Settings → Environment Variables
→ Update REACT_APP_API_URL to your Render URL
→ Trigger redeploy

❌ Backend database empty
→ SQLite data resets on Render free tier
→ For production: Use PostgreSQL (Render paid tier)
→ Users will need to recreate accounts

═══════════════════════════════════════════════════════════════════════════

📊 WHAT HAPPENS WHEN YOU DEPLOY

✅ Vercel (Frontend):
- Builds React app with TypeScript
- Runs: npm run build
- Deploys to global CDN
- Gets HTTPS certificate
- Auto-updates on git push

✅ Render (Backend):
- Installs Python dependencies
- Creates SQLite database
- Starts FastAPI server
- Gets HTTPS certificate
- Scales automatically

═══════════════════════════════════════════════════════════════════════════

🎯 QUICK REFERENCE

GitHub Token: https://github.com/settings/tokens
Vercel Dashboard: https://vercel.com/dashboard
Render Dashboard: https://render.com/dashboard
Your Git Repo: https://github.com/YOUR_USERNAME/pgmt

═══════════════════════════════════════════════════════════════════════════

Ready to deploy? Start with STEP 1️⃣ above! 🚀

═══════════════════════════════════════════════════════════════════════════
