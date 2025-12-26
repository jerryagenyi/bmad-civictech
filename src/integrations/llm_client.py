"""
LLM Client for AI Dev Team

Unified client for accessing local and cloud LLMs through your existing LiteLLM setup.
"""

import asyncio
import aiohttp
import json
from typing import Dict, Any, List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class LLMClient:
    """
    Unified LLM client that connects to your existing LiteLLM API.
    
    Supports both local (Ollama) and cloud models through a single interface.
    """
    
    def __init__(
        self,
        base_url: str = "https://llm.jerryagenyi.xyz",
        timeout: int = 60,
        max_retries: int = 3
    ):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.max_retries = max_retries
        self.session: Optional[aiohttp.ClientSession] = None

        # Agent-specific model mapping (matches your LiteLLM web UI setup)
        self.agent_models = {
            "orchestrator": "ollama/deepseek-r1-tool-calling:14b",
            "code_reviewer": "ollama/qwen2.5-coder:7b",
            "devops": "ollama/codellama:13b-instruct",
            "researcher": "ollama/openchat:7b-v3.5-1210",
            "product_manager": "ollama/openchat:7b-v3.5-1210",
            "task_manager": "ollama/llama3.2:latest",
            "documentation": "ollama/llama3.2:latest"
        }

    def get_agent_model(self, agent_name: str) -> str:
        """Get the optimal model for a specific agent."""
        agent_key = agent_name.lower().replace(" ", "_").replace("agent", "").strip("_")
        return self.agent_models.get(agent_key, "ollama/llama3.2:latest")
    
    async def __aenter__(self):
        """Async context manager entry."""
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=self.timeout)
        )
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        if self.session:
            await self.session.close()
    
    async def chat_completion(
        self,
        model: str,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 2000,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Send a chat completion request to the LLM.
        
        Args:
            model: Model name (e.g., 'deepseek-r1-tool-calling', 'llama3.2')
            messages: List of message objects with 'role' and 'content'
            temperature: Sampling temperature (0.0 to 1.0)
            max_tokens: Maximum tokens to generate
            **kwargs: Additional parameters
            
        Returns:
            Response from the LLM API
        """
        if not self.session:
            raise RuntimeError("LLMClient must be used as async context manager")
        
        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            **kwargs
        }
        
        url = f"{self.base_url}/chat/completions"
        
        for attempt in range(self.max_retries):
            try:
                async with self.session.post(url, json=payload) as response:
                    if response.status == 200:
                        result = await response.json()
                        logger.info(f"LLM request successful: {model}")
                        return result
                    else:
                        error_text = await response.text()
                        logger.error(f"LLM request failed: {response.status} - {error_text}")
                        if attempt < self.max_retries - 1:
                            await asyncio.sleep(2 ** attempt)  # Exponential backoff
                            continue
                        raise Exception(f"LLM request failed: {response.status} - {error_text}")
            
            except asyncio.TimeoutError:
                logger.error(f"LLM request timeout (attempt {attempt + 1})")
                if attempt < self.max_retries - 1:
                    await asyncio.sleep(2 ** attempt)
                    continue
                raise Exception("LLM request timeout after all retries")
            
            except Exception as e:
                logger.error(f"LLM request error: {e}")
                if attempt < self.max_retries - 1:
                    await asyncio.sleep(2 ** attempt)
                    continue
                raise
    
    async def get_available_models(self) -> List[str]:
        """Get list of available models from LiteLLM."""
        if not self.session:
            raise RuntimeError("LLMClient must be used as async context manager")
        
        try:
            async with self.session.get(f"{self.base_url}/models") as response:
                if response.status == 200:
                    data = await response.json()
                    return [model['id'] for model in data.get('data', [])]
                else:
                    logger.error(f"Failed to get models: {response.status}")
                    return []
        except Exception as e:
            logger.error(f"Error getting models: {e}")
            return []
    
    async def health_check(self) -> bool:
        """Check if the LiteLLM API is healthy."""
        if not self.session:
            raise RuntimeError("LLMClient must be used as async context manager")
        
        try:
            async with self.session.get(f"{self.base_url}/health") as response:
                return response.status == 200
        except Exception as e:
            logger.error(f"Health check failed: {e}")
            return False


class AgentLLMClient:
    """
    Agent-specific LLM client with predefined model assignments.
    
    Each agent gets a specific model optimized for their tasks.
    """
    
    def __init__(self, agent_name: str, base_url: str = "http://localhost:4000"):
        self.agent_name = agent_name
        self.base_url = base_url
        
        # Agent-specific model assignments
        self.agent_models = {
            "orchestrator": "deepseek-r1-tool-calling",
            "code_reviewer": "qwen2.5-coder", 
            "devops": "codellama-13b",
            "researcher": "openchat-7b",
            "product_manager": "openchat-7b",
            "task_manager": "llama3.2",
            "documentation": "llama3.2"
        }
        
        # Agent-specific temperature settings
        self.agent_temperatures = {
            "orchestrator": 0.3,
            "code_reviewer": 0.1,
            "devops": 0.2,
            "researcher": 0.7,
            "product_manager": 0.7,
            "task_manager": 0.5,
            "documentation": 0.5
        }
    
    async def generate_response(
        self,
        prompt: str,
        context: str = "",
        max_tokens: int = 2000,
        **kwargs
    ) -> str:
        """
        Generate a response for this specific agent.
        
        Args:
            prompt: The input prompt
            context: Additional context
            max_tokens: Maximum tokens to generate
            **kwargs: Additional parameters
            
        Returns:
            Generated response text
        """
        model = self.agent_models.get(self.agent_name, "llama3.2")
        temperature = self.agent_temperatures.get(self.agent_name, 0.5)
        
        messages = [
            {"role": "system", "content": f"You are the {self.agent_name} in an AI development team."},
            {"role": "user", "content": f"Context: {context}\n\nPrompt: {prompt}"}
        ]
        
        async with LLMClient(self.base_url) as client:
            response = await client.chat_completion(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                **kwargs
            )
            
            return response['choices'][0]['message']['content']
    
    async def get_model_info(self) -> Dict[str, Any]:
        """Get information about the model assigned to this agent."""
        model = self.agent_models.get(self.agent_name, "llama3.2")
        temperature = self.agent_temperatures.get(self.agent_name, 0.5)
        
        return {
            "agent_name": self.agent_name,
            "assigned_model": model,
            "temperature": temperature,
            "base_url": self.base_url
        }


# Example usage and testing
async def test_llm_connection():
    """Test the LLM connection and available models."""
    async with LLMClient() as client:
        # Health check
        if await client.health_check():
            print("✅ LiteLLM API is healthy")
        else:
            print("❌ LiteLLM API is not responding")
            return
        
        # Get available models
        models = await client.get_available_models()
        print(f"📋 Available models: {models}")
        
        # Test a simple request
        try:
            response = await client.chat_completion(
                model="llama3.2",
                messages=[{"role": "user", "content": "Hello, AI Dev Team!"}],
                max_tokens=50
            )
            print(f"✅ Test response: {response['choices'][0]['message']['content']}")
        except Exception as e:
            print(f"❌ Test request failed: {e}")


if __name__ == "__main__":
    asyncio.run(test_llm_connection())
