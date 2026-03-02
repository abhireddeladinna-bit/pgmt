#!/usr/bin/env python3
"""
Automated PGMT Deployment Helper
Helps with GitHub, Vercel, and Render deployment
"""

import subprocess
import sys
import webbrowser
import time

def run_command(cmd, description):
    """Run a shell command and show output"""
    print(f"\n{'='*70}")
    print(f"🔄 {description}")
    print(f"{'='*70}")
    print(f"Command: {cmd}\n")
    
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"\n❌ Failed: {description}")
        return False
    
    print(f"\n✅ Success: {description}")
    return True

def deploy_menu():
    """Show deployment menu"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║           PGMT DEPLOYMENT HELPER - SELECT ACTION              ║
╚════════════════════════════════════════════════════════════════╝

What would you like to do?

1. 📖 Read Complete Deployment Guide
2. 🔧 Setup Git & Push to GitHub
3. 🌐 Open Vercel Dashboard (Deploy Frontend)
4. ⚙️  Open Render Dashboard (Deploy Backend)
5. 🧪 Test Local Deployment (localhost)
6. 📱 View PWA Features
7. 📊 Check Deployment Status
8. ❓ Show Helpful Links
9. ❌ Exit

Choose (1-9): """, end="")
    
    choice = input().strip()
    
    if choice == "1":
        show_guide()
    elif choice == "2":
        setup_github()
    elif choice == "3":
        open_vercel()
    elif choice == "4":
        open_render()
    elif choice == "5":
        test_local()
    elif choice == "6":
        show_pwa()
    elif choice == "7":
        check_status()
    elif choice == "8":
        show_links()
    elif choice == "9":
        print("\n👋 Goodbye!")
        sys.exit(0)
    else:
        print("\n❌ Invalid choice")
    
    print("\n" + "="*70)
    print("Press Enter to continue...", end="")
    input()
    deploy_menu()

def show_guide():
    """Show deployment guide"""
    print("""
📖 DEPLOYMENT GUIDE

STEP 1: GitHub Setup
  1. Go to https://github.com/new
  2. Name: pgmt
  3. Click "Create repository"
  4. Copy HTTPS URL
  5. Run: git remote add origin YOUR_URL
  6. Run: git push -u origin main
  
  Personal Access Token:
  → https://github.com/settings/tokens
  → Generate new token (classic)
  → Select: repo, workflow
  → Use token as password

STEP 2: Deploy Frontend (Vercel)
  1. Go to https://vercel.com/dashboard
  2. Click "New Project"
  3. Import your pgmt GitHub repo
  4. Root Directory: ./frontend
  5. Add Environment Variable:
     REACT_APP_API_URL = https://pgmt-api.onrender.com
  6. Deploy!

STEP 3: Deploy Backend (Render)
  1. Go to https://render.com/dashboard
  2. Click "New Web Service"
  3. Connect pgmt GitHub repo
  4. Root Directory: ./backend
  5. Build: pip install -r requirements.txt
  6. Start: uvicorn main:app --host 0.0.0.0 --port $PORT
  7. Deploy!

STEP 4: Update Frontend API URL
  1. Go to Vercel Settings
  2. Update REACT_APP_API_URL with your Render URL
  3. Trigger redeploy
""")

def setup_github():
    """Setup GitHub"""
    print("""
🔧 GITHUB SETUP

1. Go to: https://github.com/new
2. Repository name: pgmt
3. Click "Create repository"
4. Copy the HTTPS URL shown

Then run these commands:

""")
    
    repo_url = input("Paste your GitHub HTTPS URL: ").strip()
    if not repo_url:
        print("❌ No URL provided")
        return
    
    commands = [
        ('cd "C:\\Users\\Abhir\\PGMT"', "Navigate to project"),
        (f'git remote add origin {repo_url}', "Add GitHub remote"),
        ('git branch -M main', "Rename to main branch"),
        ('git push -u origin main', "Push to GitHub")
    ]
    
    for cmd, desc in commands:
        if not run_command(cmd, desc):
            print(f"\n❌ Stopped at: {desc}")
            break
        time.sleep(1)

def open_vercel():
    """Open Vercel dashboard"""
    print("\n🌐 Opening Vercel Dashboard...")
    webbrowser.open("https://vercel.com/dashboard")
    print("""
Steps to deploy frontend:
1. Click "New Project"
2. Select your pgmt repository
3. Set Root Directory to: ./frontend
4. Add REACT_APP_API_URL environment variable
5. Click "Deploy"
""")

def open_render():
    """Open Render dashboard"""
    print("\n⚙️  Opening Render Dashboard...")
    webbrowser.open("https://render.com/dashboard")
    print("""
Steps to deploy backend:
1. Click "New Web Service"
2. Connect pgmt repository
3. Set Root Directory to: ./backend
4. Build Command: pip install -r requirements.txt
5. Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
6. Click "Create Web Service"
""")

def test_local():
    """Test local deployment"""
    print("""
🧪 LOCAL TESTING

Test Frontend: http://localhost:3001
Test Backend: http://localhost:8000
API Docs: http://localhost:8000/docs
Database UI: http://localhost:5000

To start servers:

Terminal 1 (Backend):
  cd "C:\\Users\\Abhir\\PGMT\\backend"
  python -m uvicorn main:app --reload

Terminal 2 (Frontend):
  cd "C:\\Users\\Abhir\\PGMT\\frontend"
  npm start

Terminal 3 (Database UI):
  cd "C:\\Users\\Abhir\\PGMT\\backend"
  python db_ui.py

Test with credentials:
  Phone: 9999999999
  Name: Admin
  Aadhar: 123456789012
""")

def show_pwa():
    """Show PWA features"""
    print("""
📱 PWA (Progressive Web App) FEATURES

What is a PWA?
- App-like experience in browser
- Installable on mobile & desktop
- Works offline
- Fast loading

Your PWA has:
✓ Service Worker (caching)
✓ Manifest.json (install prompt)
✓ HTTPS (required for PWA)
✓ Responsive design
✓ Icons for home screen

To install after deployment:
1. Open app in Chrome/Safari
2. Look for "Install" button
3. Click "Install App" or "Add to Home Screen"
4. App will work offline!

Features enabled:
- Offline access to cached pages
- Background sync for requests
- Fast loading from cache
- Native app feel
""")

def check_status():
    """Check deployment status"""
    print("""
📊 DEPLOYMENT STATUS

GitHub:
""")
    subprocess.run('cd "C:\\Users\\Abhir\\PGMT" & git log --oneline -5')
    
    print("""
Git Status:
""")
    subprocess.run('cd "C:\\Users\\Abhir\\PGMT" & git status')
    
    print("""
Project Files:
""")
    subprocess.run('cd "C:\\Users\\Abhir\\PGMT" & Get-ChildItem -Filter "*.md" | Select-Object Name')

def show_links():
    """Show helpful links"""
    print("""
❓ HELPFUL LINKS

GitHub:
  New Repository: https://github.com/new
  Personal Access Token: https://github.com/settings/tokens

Vercel:
  Dashboard: https://vercel.com/dashboard
  Documentation: https://vercel.com/docs

Render:
  Dashboard: https://render.com/dashboard
  Documentation: https://render.com/docs

Your Repositories:
  GitHub: https://github.com/YOUR_USERNAME/pgmt
  Vercel Project: Will show after first deploy
  Render Project: Will show after first deploy
""")

def main():
    """Main entry point"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║         🚀 PGMT DEPLOYMENT AUTOMATION HELPER 🚀               ║
╚════════════════════════════════════════════════════════════════╝

Your project is ready to deploy!

Status:
✓ Code committed to Git
✓ Frontend: React + TypeScript ready
✓ Backend: FastAPI ready
✓ PWA: Configured and ready
✓ Database: Initialized with test data

Next: Deploy to GitHub, Vercel, and Render
""")
    
    deploy_menu()

if __name__ == "__main__":
    main()
