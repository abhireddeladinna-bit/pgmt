# PGMT - PG Management Tool

A Progressive Web App (PWA) for managing Paying Guest accommodations with features for meal tracking, service requests, and admin dashboard.

## Features

### Tenant Features
- **Meal Tracker**: Daily meal preferences (Breakfast, Lunch, Dinner) with Veg/Non-Veg options
- **Time-based Cutoffs**: Auto-disable meal toggle after 9 AM (Lunch) and 7 PM (Dinner)
- **Service Requests**: Report issues with status tracking
- **Local Perks**: Access to exclusive deals and discounts
- **Profile**: View and manage personal information

### Admin Features
- **Meal Summary**: View daily eating count (Veg/Non-Veg breakdown)
- **Service Request Management**: View and close open requests
- **Food Inventory**: Plan meals based on preferences

## Tech Stack

- **Frontend**: React 18 + Ant Design
- **Backend**: FastAPI + SQLite
- **PWA Features**: Service Worker + Web Manifest
- **Deployment**: Vercel (Frontend) + Render/Railway (Backend)

## Project Structure

```
PGMT/
├── frontend/              # React PWA application
│   ├── public/
│   │   ├── index.html
│   │   ├── manifest.json  # PWA manifest
│   │   └── service-worker.js
│   ├── src/
│   │   ├── pages/         # Page components
│   │   ├── App.js
│   │   ├── index.js
│   │   └── styles/
│   └── package.json
└── backend/               # FastAPI server
    ├── main.py
    ├── requirements.txt
    └── pgmt.db            # SQLite database (auto-created)
```

## Local Setup

### Prerequisites
- Node.js 16+ (for frontend)
- Python 3.8+ (for backend)
- npm or yarn

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
echo "REACT_APP_API_URL=http://localhost:8000" > .env

# Start development server
npm start
```

Frontend will be available at: `http://localhost:3000`

### Test Credentials

**Tenant Login:**
- Phone: Any 10 digits
- Name: Any name
- Aadhar: Any 12 digits

**Admin Login (preset):**
- Phone: 9999999999
- Name: Admin
- Aadhar: 123456789012

## Free Deployment Guide

### Option 1: Deploy Backend on Render (Recommended)

1. **Prepare Backend**
   - Push your code to GitHub
   - Create `Procfile` in backend folder:
     ```
     web: uvicorn main:app --host 0.0.0.0 --port $PORT
     ```

2. **Deploy on Render**
   - Go to [render.com](https://render.com)
   - Sign up with GitHub
   - Create new "Web Service"
   - Connect your GitHub repo
   - Set build command: `pip install -r requirements.txt`
   - Set start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - Environment: Python 3.11

3. **Get Backend URL**
   - After deployment, you'll get a URL like: `https://pgmt-api.onrender.com`

### Option 2: Deploy Backend on Railway

1. Go to [railway.app](https://railway.app)
2. Create new project, connect GitHub repo
3. Railway will auto-detect Python project
4. Set PORT environment variable in settings
5. Get the public domain URL

### Deploy Frontend on Vercel

1. **Prepare Frontend**
   - Create `vercel.json`:
     ```json
     {
       "env": {
         "REACT_APP_API_URL": "@api_url"
       }
     }
     ```

2. **Deploy on Vercel**
   - Go to [vercel.com](https://vercel.com)
   - Sign up with GitHub
   - Import your project
   - In Environment Variables, add:
     ```
     REACT_APP_API_URL=https://pgmt-api.onrender.com
     ```
   - Deploy!

3. **Access Your App**
   - Vercel will give you a URL like: `https://pgmt.vercel.app`

### Alternative: Deploy on GitHub Pages (Frontend only)

1. Add to `package.json`:
   ```json
   "homepage": "https://yourusername.github.io/PGMT"
   ```

2. Install gh-pages:
   ```bash
   npm install --save-dev gh-pages
   ```

3. Add scripts:
   ```json
   "predeploy": "npm run build",
   "deploy": "gh-pages -d build"
   ```

4. Deploy:
   ```bash
   npm run deploy
   ```

## Database

SQLite database (`pgmt.db`) is automatically created when the backend starts. It contains tables for:
- Users
- Meals
- Service Requests

## API Endpoints

### Authentication
- `POST /api/auth/login` - Tenant login
- `POST /api/auth/admin-login` - Admin login

### Meals
- `POST /api/meals` - Create meal preference
- `GET /api/meals/{date}` - Get meals for a date
- `PUT /api/meals/{id}` - Update meal preference

### Service Requests
- `POST /api/service-requests` - Create request
- `GET /api/service-requests` - Get all requests
- `GET /api/service-requests/user/{user_id}` - Get user's requests
- `PUT /api/service-requests/{id}` - Update request status

### Admin
- `GET /api/admin/meal-summary/{date}` - Daily meal summary

## PWA Features

The app includes:
- **Web Manifest** for "Add to Home Screen"
- **Service Worker** for offline functionality
- **Mobile-optimized UI** with Ant Design
- **Bottom Navigation** for easy mobile access

To install as app:
1. Open on mobile/desktop browser
2. Look for "Install App" prompt
3. Click install
4. App appears on home screen like native app

## Troubleshooting

### CORS Issues
If frontend can't reach backend, ensure backend has proper CORS setup (already included in `main.py`)

### Service Worker Not Registering
Clear browser cache and hard reload (Ctrl+Shift+R)

### Database Lock Error
Backend is already running. Kill previous process and restart.

### Port Already in Use
Change port:
```bash
uvicorn main:app --port 8001
```

Update frontend `.env`:
```
REACT_APP_API_URL=http://localhost:8001
```

## Future Enhancements

- WhatsApp notifications integration
- Push notifications for service requests
- Meal payment tracking
- Maintenance logs
- User ratings & feedback
- Mobile app (React Native)

## License

MIT

## Support

For issues or questions, contact the admin.

# pgmt