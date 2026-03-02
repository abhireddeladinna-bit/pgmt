# PGMT Frontend - Setup Instructions

## Local Development

### 1. Install Dependencies
```bash
npm install
```

### 2. Configure Environment
Create `.env` file in `frontend` folder:
```
REACT_APP_API_URL=http://localhost:8000
```

### 3. Start Development Server
```bash
npm start
```

App opens at: `http://localhost:3000`

## Build for Production

```bash
npm run build
```

Creates optimized build in `build/` folder.

## PWA Features

### Service Worker
- Located in `public/service-worker.js`
- Caches assets for offline access
- Auto-registers in `src/index.js`

### Web Manifest
- Located in `public/manifest.json`
- Enables "Add to Home Screen" on mobile
- Configures app icon, name, colors

### Testing PWA Locally
1. Build: `npm run build`
2. Serve: `npx serve -s build`
3. Open in Chrome
4. Look for "Install" prompt (or menu → "Install app")

## Deployment

### On Vercel (Recommended)

1. Push to GitHub (select `frontend` folder)
2. Import on Vercel
3. Framework: Create React App
4. Environment Variables:
   ```
   REACT_APP_API_URL=https://your-backend-url.onrender.com
   ```
5. Deploy!

### On Netlify

1. Connect GitHub
2. Build Command: `npm run build`
3. Publish Directory: `build`
4. Add environment variable `REACT_APP_API_URL`
5. Deploy!

### On GitHub Pages

1. Update `package.json`:
   ```json
   "homepage": "https://yourusername.github.io/PGMT"
   ```

2. Install gh-pages:
   ```bash
   npm install --save-dev gh-pages
   ```

3. Add scripts to `package.json`:
   ```json
   "predeploy": "npm run build",
   "deploy": "gh-pages -d build"
   ```

4. Deploy:
   ```bash
   npm run deploy
   ```

## Project Structure

```
frontend/
├── public/
│   ├── index.html
│   ├── manifest.json (PWA)
│   └── service-worker.js (PWA)
├── src/
│   ├── pages/
│   │   ├── Login.js
│   │   ├── TenantDashboard.js
│   │   ├── MealTracker.js
│   │   ├── ServiceRequests.js
│   │   ├── Perks.js
│   │   ├── AdminDashboard.js
│   │   └── Profile.js
│   ├── styles/
│   │   ├── Login.css
│   │   └── App.css
│   ├── App.js
│   └── index.js
└── package.json
```

## Key Technologies

- **React 18**: UI framework
- **Ant Design 5**: Component library
- **React Router 6**: Navigation
- **Axios**: HTTP client
- **date-fns**: Date utilities

## Troubleshooting

### Port 3000 Already in Use
```bash
npm start -- --port 3001
```

### Changes Not Reflecting
- Clear browser cache (Ctrl+Shift+Delete)
- Hard reload (Ctrl+Shift+R)
- Restart dev server

### API Connection Issues
- Check `REACT_APP_API_URL` in `.env`
- Ensure backend is running
- Check CORS settings in backend

### PWA Not Installing
- Must be HTTPS (works on localhost too)
- Service Worker must be registered
- Check manifest.json validity
- Clear all service worker cache

## Performance Tips

1. Code splitting: Routes are lazy loaded
2. Image optimization: Use WebP format
3. Bundle analysis: `npm install --save-dev source-map-explorer`

## Testing

No test suite configured yet. Add Jest + React Testing Library as needed:
```bash
npm install --save-dev @testing-library/react @testing-library/jest-dom
```
