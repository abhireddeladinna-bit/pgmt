#!/bin/bash
# PGMT Startup Script

echo "🚀 Starting PGMT Application..."
echo ""

# Start Backend
echo "📦 Starting Backend (FastAPI) on port 8000..."
cd backend
python -m uvicorn main:app --reload &
BACKEND_PID=$!
sleep 2

# Start Frontend
echo "⚛️ Starting Frontend (React) on port 3000..."
cd ../frontend
npm start &
FRONTEND_PID=$!

echo ""
echo "✅ PGMT is running!"
echo "🌐 Frontend: http://localhost:3000"
echo "📚 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both servers"

# Keep script running
wait
