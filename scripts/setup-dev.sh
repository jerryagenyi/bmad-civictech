#!/bin/bash
# AI Dev Team - Development Setup Script
# Sets up the optimal local development environment

echo "🚀 Setting up AI Dev Team development environment..."

# Check if Ollama is running
if ! curl -s http://localhost:11434/api/tags > /dev/null; then
    echo "❌ Ollama is not running. Please start Ollama first:"
    echo "   ollama serve"
    exit 1
fi

echo "✅ Ollama is running"

# Check if required models are installed
echo "🔍 Checking for required models..."

required_models=(
    "deepseek-r1-tool-calling:14b"
    "codellama:13b-instruct"
    "openchat:7b-v3.5-1210"
    "llama3.2:latest"
    "nomic-embed-text:latest"
)

missing_models=()

for model in "${required_models[@]}"; do
    if ! ollama list | grep -q "$model"; then
        missing_models+=("$model")
    fi
done

if [ ${#missing_models[@]} -gt 0 ]; then
    echo "📥 Installing missing models..."
    for model in "${missing_models[@]}"; do
        echo "   Installing $model..."
        ollama pull "$model"
    done
fi

# Check for recommended model
if ! ollama list | grep -q "qwen2.5-coder:7b"; then
    echo "📥 Installing recommended model: qwen2.5-coder:7b"
    ollama pull qwen2.5-coder:7b
fi

echo "✅ All models are ready"

# Start Docker services
echo "🐳 Starting Docker services..."
docker-compose up -d litellm

# Wait for LiteLLM to be ready
echo "⏳ Waiting for LiteLLM to be ready..."
sleep 10

# Test LiteLLM connection
if curl -s http://localhost:4000/health > /dev/null; then
    echo "✅ LiteLLM is running"
else
    echo "❌ LiteLLM failed to start. Check logs:"
    echo "   docker-compose logs litellm"
    exit 1
fi

# Test model routing
echo "🧪 Testing model routing..."
curl -s -X POST http://localhost:4000/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "llama3.2",
    "messages": [{"role": "user", "content": "Hello, AI Dev Team!"}],
    "max_tokens": 50
  }' > /dev/null

if [ $? -eq 0 ]; then
    echo "✅ Model routing is working"
else
    echo "❌ Model routing failed. Check LiteLLM logs"
fi

echo ""
echo "🎉 AI Dev Team development environment is ready!"
echo ""
echo "📋 Available services:"
echo "   - Ollama: http://localhost:11434"
echo "   - LiteLLM: http://localhost:4000"
echo "   - Supabase: Your cloud database"
echo ""
echo "🚀 Next steps:"
echo "   1. Set up your .env file with Supabase credentials"
echo "   2. Run: python main.py"
echo "   3. Start building your AI dev team!"
echo ""
echo "📚 Useful commands:"
echo "   - View logs: docker-compose logs litellm"
echo "   - Stop services: docker-compose down"
echo "   - Restart: docker-compose restart litellm"
