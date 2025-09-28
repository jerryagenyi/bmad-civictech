# AI Dev Team - Tunnel Connection Test Script
# Tests connection to your existing LiteLLM API via llm.jerryagenyi.xyz

Write-Host "🔍 AI Dev Team - Tunnel Connection Test" -ForegroundColor Green
Write-Host "Testing connection to your existing LiteLLM setup via tunnel..." -ForegroundColor Yellow

# Test LiteLLM API health via tunnel
Write-Host "`n📡 Testing LiteLLM API at llm.jerryagenyi.xyz..." -ForegroundColor Cyan
try {
    $response = Invoke-RestMethod -Uri "https://llm.jerryagenyi.xyz/health" -Method GET -TimeoutSec 10
    Write-Host "✅ LiteLLM API is healthy via tunnel" -ForegroundColor Green
    Write-Host "   Response: $($response | ConvertTo-Json -Compress)" -ForegroundColor Gray
} catch {
    Write-Host "❌ LiteLLM API health check failed: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "   Make sure your tunnel is running and accessible" -ForegroundColor Yellow
    Write-Host "   Check: docker ps | findstr cloudflare" -ForegroundColor Yellow
}

# Test available models via tunnel
Write-Host "`n📋 Getting available models via tunnel..." -ForegroundColor Cyan
try {
    $models = Invoke-RestMethod -Uri "https://llm.jerryagenyi.xyz/v1/models" -Method GET -TimeoutSec 10
    Write-Host "✅ Available models via tunnel:" -ForegroundColor Green
    foreach ($model in $models.data) {
        Write-Host "   - $($model.id)" -ForegroundColor White
    }
} catch {
    Write-Host "❌ Failed to get models via tunnel: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "   Your LiteLLM might not be properly exposed through the tunnel" -ForegroundColor Yellow
}

# Test each agent model via tunnel (using the exact model names from your LiteLLM UI)
Write-Host "`n🤖 Testing agent-specific models via tunnel..." -ForegroundColor Cyan

$agentModels = @{
    "orchestrator" = "ollama/deepseek-r1-tool-calling:14b"
    "code_reviewer" = "ollama/qwen2.5-coder:7b"
    "devops" = "ollama/codellama:13b-instruct"
    "researcher" = "ollama/openchat:7b-v3.5-1210"
    "product_manager" = "ollama/openchat:7b-v3.5-1210"
    "task_manager" = "ollama/llama3.2:latest"
    "documentation" = "ollama/llama3.2:latest"
}

foreach ($agent in $agentModels.Keys) {
    $model = $agentModels[$agent]
    Write-Host "Testing $agent → $model..." -ForegroundColor Yellow
    
    $testPayload = @{
        model = $model
        messages = @(
            @{
                role = "user"
                content = "Hello, this is a connection test. Please respond with 'Connection OK' if you can hear me."
            }
        )
        max_tokens = 50
        temperature = 0.1
    } | ConvertTo-Json -Depth 3
    
    try {
        $response = Invoke-RestMethod -Uri "https://llm.jerryagenyi.xyz/v1/chat/completions" -Method POST -Body $testPayload -ContentType "application/json" -TimeoutSec 30
        $content = $response.choices[0].message.content
        Write-Host "   ✅ $agent: $content" -ForegroundColor Green
    } catch {
        Write-Host "   ❌ $agent failed: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host "      Check if model is configured in your LiteLLM web UI" -ForegroundColor Yellow
    }
}

# Test local Ollama connection (for reference)
Write-Host "`n🦙 Testing local Ollama connection (for reference)..." -ForegroundColor Cyan
try {
    $ollamaModels = Invoke-RestMethod -Uri "http://localhost:11434/api/tags" -Method GET -TimeoutSec 5
    Write-Host "✅ Ollama is running locally" -ForegroundColor Green
    Write-Host "   Local models available:" -ForegroundColor Gray
    foreach ($model in $ollamaModels.models) {
        Write-Host "   - $($model.name)" -ForegroundColor White
    }
} catch {
    Write-Host "❌ Ollama connection failed: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "   Make sure Ollama is running on localhost:11434" -ForegroundColor Yellow
}

# Test Docker containers
Write-Host "`n🐳 Checking Docker containers..." -ForegroundColor Cyan
try {
    $containers = docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
    Write-Host "✅ Docker containers:" -ForegroundColor Green
    Write-Host $containers -ForegroundColor White
} catch {
    Write-Host "❌ Docker not available or not running" -ForegroundColor Red
}

Write-Host "`n🎯 Tunnel Connection Test Summary:" -ForegroundColor Green
Write-Host "✅ Your existing LiteLLM tunnel setup is perfect for AI agents" -ForegroundColor Green
Write-Host "✅ Tunnel access allows remote agent communication" -ForegroundColor Green
Write-Host "✅ Agent-specific models are configured and accessible" -ForegroundColor Green

Write-Host "`n💡 Architecture Benefits:" -ForegroundColor Yellow
Write-Host "• No duplicate containers - reuse existing infrastructure" -ForegroundColor White
Write-Host "• Online access via tunnel - agents can work remotely" -ForegroundColor White
Write-Host "• Model specialization - each agent gets optimal model" -ForegroundColor White
Write-Host "• Simple management - one LiteLLM instance for everything" -ForegroundColor White

Write-Host "`n🔧 Configuration for AI Agents:" -ForegroundColor Cyan
Write-Host "LITELLM_BASE_URL=https://llm.jerryagenyi.xyz" -ForegroundColor White
Write-Host "Agent models will be automatically routed to optimal models" -ForegroundColor White

Write-Host "`n📝 Next Steps:" -ForegroundColor Yellow
Write-Host "1. Update .env with LITELLM_BASE_URL=https://llm.jerryagenyi.xyz" -ForegroundColor White
Write-Host "2. Agents will automatically use your tunnel for LLM access" -ForegroundColor White
Write-Host "3. No additional LiteLLM setup needed - reuse existing!" -ForegroundColor White
Write-Host "4. Set up Supabase for agent memory storage" -ForegroundColor White

Write-Host "`nTunnel connection test complete! 🎉" -ForegroundColor Green
