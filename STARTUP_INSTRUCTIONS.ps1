# PGMT Startup Script for Windows PowerShell
# Open two separate terminals for backend and frontend

Write-Host "╔════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║   🚀 PGMT APPLICATION STARTUP GUIDE 🚀        ║" -ForegroundColor Green
Write-Host "╚════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""

Write-Host "📌 To run the application, open TWO PowerShell windows:" -ForegroundColor Yellow
Write-Host ""

Write-Host "TERMINAL 1 - Backend:" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "cd C:\Users\Abhir\PGMT\backend" -ForegroundColor White
Write-Host "python -m uvicorn main:app --reload" -ForegroundColor White
Write-Host ""
Write-Host "Expected output:" -ForegroundColor Gray
Write-Host "  INFO:     Uvicorn running on http://127.0.0.1:8000" -ForegroundColor Gray
Write-Host ""

Write-Host "TERMINAL 2 - Frontend:" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "cd C:\Users\Abhir\PGMT\frontend" -ForegroundColor White
Write-Host "npm install  (first time only)" -ForegroundColor White
Write-Host "npm start" -ForegroundColor White
Write-Host ""
Write-Host "Expected output:" -ForegroundColor Gray
Write-Host "  webpack compiled successfully" -ForegroundColor Gray
Write-Host "  Compiled successfully!" -ForegroundColor Gray
Write-Host ""

Write-Host "THEN:" -ForegroundColor Yellow
Write-Host "════════════════════════════════════════════════════" -ForegroundColor Yellow
Write-Host "1. Open browser: http://localhost:3000" -ForegroundColor White
Write-Host "2. Login with:" -ForegroundColor White
Write-Host "   Phone: 9999999999" -ForegroundColor Green
Write-Host "   Name: Admin" -ForegroundColor Green
Write-Host "   Aadhar: 123456789012" -ForegroundColor Green
Write-Host ""

Write-Host "API DOCUMENTATION:" -ForegroundColor Yellow
Write-Host "  http://localhost:8000/docs (Swagger UI)" -ForegroundColor Cyan
Write-Host ""
