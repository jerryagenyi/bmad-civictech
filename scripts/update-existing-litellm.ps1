# AI Dev Team - Update Existing LiteLLM Configuration
# Updates your existing litellm-api container to use our configuration

Write-Host "🔧 Updating existing LiteLLM configuration..." -ForegroundColor Green

# Check if litellm-api container is running
try {
    $containerInfo = docker ps --filter "name=litellm-api" --format "table {{.Names}}\t{{.Status}}"
    if ($containerInfo -match "litellm-api") {
        Write-Host "✅ Found running litellm-api container" -ForegroundColor Green
    } else {
        Write-Host "❌ litellm-api container not found. Please start your existing Docker Compose first." -ForegroundColor Red
        exit 1
    }
} catch {
    Write-Host "❌ Error checking Docker containers" -ForegroundColor Red
    exit 1
}

# Check if our config file exists
if (-not (Test-Path "config/litellm.yaml")) {
    Write-Host "❌ config/litellm.yaml not found. Please run the setup first." -ForegroundColor Red
    exit 1
}

Write-Host "✅ Found litellm.yaml configuration" -ForegroundColor Green

# Copy our config to a location accessible by your Docker Compose
$configPath = "config/litellm.yaml"
$targetPath = "litellm-config.yaml"

Copy-Item $configPath $targetPath -Force
Write-Host "📋 Copied configuration to $targetPath" -ForegroundColor Blue

Write-Host ""
Write-Host "🔧 Next steps to update your existing Docker Compose:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Find your existing docker-compose.yml file" -ForegroundColor White
Write-Host "2. Update the litellm-api service with these additions:" -ForegroundColor White
Write-Host ""
Write-Host "   volumes:" -ForegroundColor Cyan
Write-Host "     - ./litellm-config.yaml:/app/litellm.yaml:ro" -ForegroundColor Cyan
Write-Host ""
Write-Host "   environment:" -ForegroundColor Cyan
Write-Host "     - OLLAMA_BASE_URL=http://host.docker.internal:11434" -ForegroundColor Cyan
Write-Host ""
Write-Host "   command: litellm --config /app/litellm.yaml" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. Restart your Docker Compose:" -ForegroundColor White
Write-Host "   docker-compose down && docker-compose up -d" -ForegroundColor Cyan
Write-Host ""
Write-Host "4. Test the connection:" -ForegroundColor White
Write-Host "   curl http://localhost:4000/health" -ForegroundColor Cyan
Write-Host ""
Write-Host "🎯 Your AI agents will then use:" -ForegroundColor Green
Write-Host "   - LiteLLM API: http://localhost:4000" -ForegroundColor White
Write-Host "   - Cloudflare Tunnel: Your existing tunnel URL" -ForegroundColor White
Write-Host "   - Ollama: http://localhost:11434 (via host.docker.internal)" -ForegroundColor White
