# PowerShell script to run SkillLens
Write-Host "🚀 Starting SkillLens server..." -ForegroundColor Green
Write-Host "📊 Access the application at: http://localhost:5000" -ForegroundColor Cyan
Write-Host "🛑 Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""
python app.py
