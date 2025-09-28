# AI Dev Team - Development Setup Script (PowerShell)
# Sets up the optimal local development environment

Write-Host "🚀 Setting up AI Dev Team development environment..." -ForegroundColor Green

# Check if Ollama is running
try {
    $response = Invoke-RestMethod -Uri "http://localhost:11434/api/tags" -Method Get -TimeoutSec 5
    Write-Host "✅ Ollama is running" -ForegroundColor Green
} catch {
    Write-Host "❌ Ollama is not running. Please start Ollama first:" -ForegroundColor Red
    Write-Host "   ollama serve" -ForegroundColor Yellow
    exit 1
}

# Check if required models are installed
Write-Host "🔍 Checking for required models..." -ForegroundColor Blue

$requiredModels = @(
    "deepseek-r1-tool-calling:14b",
    "codellama:13b-instruct", 
    "openchat:7b-v3.5-1210",
    "llama3.2:latest",
    "nomic-embed-text:latest"
)

$missingModels = @()

foreach ($model in $requiredModels) {
    $ollamaList = ollama list
    if ($ollamaList -notmatch $model) {
        $missingModels += $model
    }
}

if ($missingModels.Count -gt 0) {
    Write-Host "📥 Installing missing models..." -ForegroundColor Blue
    foreach ($model in $missingModels) {
        Write-Host "   Installing $model..." -ForegroundColor Yellow
        ollama pull $model
    }
}

# Check for recommended model
$ollamaList = ollama list
if ($ollamaList -notmatch "qwen2.5-coder:7b") {
    Write-Host "📥 Installing recommended model: qwen2.5-coder:7b" -ForegroundColor Blue
    ollama pull qwen2.5-coder:7b
}

Write-Host "✅ All models are ready" -ForegroundColor Green

# Start Docker services
Write-Host "🐳 Starting Docker services..." -ForegroundColor Blue
docker-compose up -d litellm

# Wait for LiteLLM to be ready
Write-Host "⏳ Waiting for LiteLLM to be ready..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

# Test LiteLLM connection
try {
    $response = Invoke-RestMethod -Uri "http://localhost:4000/health" -Method Get -TimeoutSec 5
    Write-Host "✅ LiteLLM is running" -ForegroundColor Green
} catch {
    Write-Host "❌ LiteLLM failed to start. Check logs:" -ForegroundColor Red
    Write-Host "   docker-compose logs litellm" -ForegroundColor Yellow
    exit 1
}

# Test model routing
Write-Host "🧪 Testing model routing..." -ForegroundColor Blue
$testPayload = @{
    model = "llama3.2"
    messages = @(@{role = "user"; content = "Hello, AI Dev Team!"})
    max_tokens = 50
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://localhost:4000/chat/completions" -Method Post -Body $testPayload -ContentType "application/json" -TimeoutSec 30
    Write-Host "✅ Model routing is working" -ForegroundColor Green
} catch {
    Write-Host "❌ Model routing failed. Check LiteLLM logs" -ForegroundColor Red
}

Write-Host ""
Write-Host "🎉 AI Dev Team development environment is ready!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Available services:" -ForegroundColor Blue
Write-Host "   - Ollama: http://localhost:11434" -ForegroundColor White
Write-Host "   - LiteLLM: http://localhost:4000" -ForegroundColor White
Write-Host "   - Supabase: Your cloud database" -ForegroundColor White
Write-Host ""
Write-Host "🚀 Next steps:" -ForegroundColor Blue
Write-Host "   1. Set up your .env file with Supabase credentials" -ForegroundColor White
Write-Host "   2. Run: python main.py" -ForegroundColor White
Write-Host "   3. Start building your AI dev team!" -ForegroundColor White
Write-Host ""
Write-Host "📚 Useful commands:" -ForegroundColor Blue
Write-Host "   - View logs: docker-compose logs litellm" -ForegroundColor White
Write-Host "   - Stop services: docker-compose down" -ForegroundColor White
Write-Host "   - Restart: docker-compose restart litellm" -ForegroundColor White
