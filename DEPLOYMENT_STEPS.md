📱 PGMT PWA - DEPLOYMENT GUIDE

═══════════════════════════════════════════════════════════════════════════

✅ LOCAL SETUP COMPLETE
Your project is ready to deploy!

═══════════════════════════════════════════════════════════════════════════

🔗 STEP 1: PUSH TO GITHUB

1. Go to https://github.com/new
2. Create a new repository called "pgmt"
3. DO NOT initialize with README (we already have one)
4. Click "Create repository"

5. Copy the HTTPS URL from GitHub (looks like):
   https://github.com/YOUR_USERNAME/pgmt.git

6. Run in PowerShell:
   cd "C:\Users\Abhir\PGMT"
   git remote add origin https://github.com/YOUR_USERNAME/pgmt.git
   git branch -M main
   git push -u origin main

   (Enter your GitHub username and personal access token)

═══════════════════════════════════════════════════════════════════════════

🚀 STEP 2: DEPLOY FRONTEND (Vercel)

1. Go to https://vercel.com/signup
2. Sign up with GitHub account (recommended)
3. Click "New Project"
4. Select your "pgmt" repository
5. Configure:
   - Root Directory: frontend
   - Framework: Create React App
   - Environment Variables:
     * REACT_APP_API_URL = https://pgmt-backend.onrender.com
6. Click "Deploy"

✅ Your frontend will be live at: https://pgmt-YOUR_TEAM.vercel.app

═══════════════════════════════════════════════════════════════════════════

⚙️ STEP 3: DEPLOY BACKEND (Render)

1. Go to https://render.com/signup
2. Sign up with GitHub account
3. Click "New +" → "Web Service"
4. Connect your GitHub "pgmt" repository
5. Configure:
   - Name: pgmt-api
   - Environment: Python
   - Region: Choose closest to you
   - Build Command: pip install -r requirements.txt
   - Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
   - Root Directory: backend
   - Environment Variables:
     * DATABASE_URL = sqlite:///./pgmt.db
6. Click "Create Web Service"

✅ Your backend will be live at: https://pgmt-api.onrender.com
⏳ First deployment takes 5-10 minutes

═══════════════════════════════════════════════════════════════════════════

🔄 STEP 4: UPDATE FRONTEND API URL

After backend is deployed:

1. In Vercel dashboard for your frontend
2. Go to Settings → Environment Variables
3. Update REACT_APP_API_URL to your Render backend URL
4. Click "Save"
5. Trigger redeploy by pushing to GitHub:
   
   git commit --allow-empty -m "Trigger redeploy with correct API URL"
   git push origin main

═══════════════════════════════════════════════════════════════════════════

✅ TESTING LIVE APPLICATION

1. Open: https://pgmt-YOUR_TEAM.vercel.app
2. Login with:
   Phone: 9999999999
   Name: Admin
   Aadhar: 123456789012

3. Or create new user with any 10-digit phone

═══════════════════════════════════════════════════════════════════════════

📱 PWA FEATURES (Available after deployment)

On mobile or desktop:
1. Open the app
2. Look for "Install" button (or menu icon)
3. Click "Add to Home Screen" / "Install App"
4. App will work offline with cached data
5. Full-screen mode, no browser chrome

═══════════════════════════════════════════════════════════════════════════

🔐 IMPORTANT NOTES

- GitHub Personal Access Token (PAT):
  * Go to https://github.com/settings/tokens
  * Click "Generate new token"
  * Select: repo, workflow
  * Copy token (use as password for git)

- Render Free Tier:
  * 750 hours/month free
  * Spins down after 15 min of inactivity
  * Database resets monthly (use external DB for production)

- Vercel Free Tier:
  * Unlimited deployments
  * No database needed (API calls to backend)

═══════════════════════════════════════════════════════════════════════════

🆘 TROUBLESHOOTING

Issue: Git push fails
→ Check GitHub Personal Access Token (not password)
→ Verify remote: git remote -v

Issue: API calls fail
→ Check REACT_APP_API_URL environment variable
→ Verify Render backend is running
→ Check CORS in main.py

Issue: PWA won't install
→ Must be HTTPS (automatic on Vercel/Render)
→ Check manifest.json in public folder
→ Check service-worker.js

Issue: Database empty after redeploy
→ SQLite data doesn't persist on Render
→ Solution: Use PostgreSQL instead (upgrade to paid)

═══════════════════════════════════════════════════════════════════════════

📊 CURRENT STATUS

✅ Source code: Git initialized and staged
✅ Frontend: TypeScript + React + Ant Design ready
✅ Backend: FastAPI ready
✅ Database: SQLite with 3 tables
✅ PWA: manifest.json + service-worker configured
✅ Tests: Users created and verified

Ready to deploy! 🚀

═══════════════════════════════════════════════════════════════════════════
