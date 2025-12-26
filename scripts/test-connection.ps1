# AI Dev Team - Connection Test Script
# Tests connection to your existing LiteLLM setup

Write-Host "🧪 Testing AI Dev Team connections..." -ForegroundColor Green

# Test LiteLLM API connection
Write-Host "🔍 Testing LiteLLM API connection..." -ForegroundColor Blue
try {
    $response = Invoke-RestMethod -Uri "http://localhost:4000/health" -Method Get -TimeoutSec 10
    Write-Host "✅ LiteLLM API is responding" -ForegroundColor Green
} catch {
    Write-Host "❌ LiteLLM API not responding. Is your Docker Compose running?" -ForegroundColor Red
    Write-Host "   Check: docker ps | findstr litellm" -ForegroundColor Yellow
    exit 1
}

# Test Ollama connection
Write-Host "🔍 Testing Ollama connection..." -ForegroundColor Blue
try {
    $response = Invoke-RestMethod -Uri "http://localhost:11434/api/tags" -Method Get -TimeoutSec 10
    Write-Host "✅ Ollama is responding" -ForegroundColor Green
    Write-Host "📋 Available models:" -ForegroundColor Blue
    $response.models | ForEach-Object { Write-Host "   - $($_.name)" -ForegroundColor White }
} catch {
    Write-Host "❌ Ollama not responding. Is Ollama running?" -ForegroundColor Red
    Write-Host "   Start with: ollama serve" -ForegroundColor Yellow
    exit 1
}

# Test LiteLLM model routing
Write-Host "🔍 Testing LiteLLM model routing..." -ForegroundColor Blue
$testPayload = @{
    model = "llama3.2"
    messages = @(@{role = "user"; content = "Hello, AI Dev Team! Test message."})
    max_tokens = 50
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://localhost:4000/chat/completions" -Method Post -Body $testPayload -ContentType "application/json" -TimeoutSec 30
    Write-Host "✅ LiteLLM model routing is working" -ForegroundColor Green
    Write-Host "📝 Test response: $($response.choices[0].message.content)" -ForegroundColor White
} catch {
    Write-Host "❌ LiteLLM model routing failed" -ForegroundColor Red
    Write-Host "   Error: $($_.Exception.Message)" -ForegroundColor Yellow
    exit 1
}

# Test Python environment
Write-Host "🔍 Testing Python environment..." -ForegroundColor Blue
try {
    $pythonVersion = python --version
    Write-Host "✅ Python is available: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python not found. Please install Python 3.8+" -ForegroundColor Red
    exit 1
}

# Test required packages
Write-Host "🔍 Testing required packages..." -ForegroundColor Blue
$requiredPackages = @("aiohttp", "pydantic", "asyncio")
foreach ($package in $requiredPackages) {
    try {
        python -c "import $package" 2>$null
        Write-Host "✅ $package is available" -ForegroundColor Green
    } catch {
        Write-Host "❌ $package not found. Install with: pip install $package" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "🎉 Connection tests completed!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Summary:" -ForegroundColor Blue
Write-Host "   - LiteLLM API: ✅ Working" -ForegroundColor White
Write-Host "   - Ollama: ✅ Working" -ForegroundColor White
Write-Host "   - Model routing: ✅ Working" -ForegroundColor White
Write-Host "   - Python: ✅ Available" -ForegroundColor White
Write-Host ""
Write-Host "🚀 Ready to start AI Dev Team!" -ForegroundColor Green
Write-Host "   Run: python main.py" -ForegroundColor White
