# AI-Powered Interview Prep Platform Startup Script (Unified Server)
Clear-Host
Write-Host "==================================================================" -ForegroundColor Magenta
Write-Host "    AI-Powered Interview Prep & Coding Practice Platform Launcher " -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Magenta

# Check backend environment
if (-not (Test-Path "backend/venv")) {
    Write-Host "[ERROR] Python virtual environment not found in backend/venv." -ForegroundColor Red
    Exit
}

# Start unified Django backend server
Write-Host "Launching Unified Server on http://localhost:8000" -ForegroundColor Yellow
Write-Host "Serving both REST API endpoints and React.js frontend assets." -ForegroundColor Gray
Start-Process powershell -WindowStyle Normal -ArgumentList "-NoExit", "-Command", "cd backend; .\venv\Scripts\python manage.py runserver 0.0.0.0:8000"

Write-Host "------------------------------------------------------------------" -ForegroundColor Magenta
Write-Host "Server launched successfully in a separate PowerShell window!" -ForegroundColor Green
Write-Host "Access the website at:" -ForegroundColor White
Write-Host "  - Local URL: http://localhost:8000" -ForegroundColor Cyan
Write-Host "" -ForegroundColor White
Write-Host "Default Accounts for Login:" -ForegroundColor White
Write-Host "  - Candidate: candidate@interviewprep.com / Password123" -ForegroundColor Cyan
Write-Host "  - Admin:     admin@interviewprep.com / Password123" -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Magenta
