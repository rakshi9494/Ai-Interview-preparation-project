# AI Interview Prep Build Script
Clear-Host
Write-Host "==================================================================" -ForegroundColor Magenta
Write-Host "             Compiling React Production Static Assets             " -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Magenta

# 1. Build React frontend
Write-Host "Building frontend assets..." -ForegroundColor Yellow
cd frontend
npm run build
cd ..

# 2. Collect Django backend static files
Write-Host "Collecting Django static files..." -ForegroundColor Yellow
cd backend
.\venv\Scripts\python manage.py collectstatic --noinput
cd ..

Write-Host "==================================================================" -ForegroundColor Magenta
Write-Host "Compilation completed successfully! Front/Back are unified." -ForegroundColor Green
Write-Host "==================================================================" -ForegroundColor Magenta
