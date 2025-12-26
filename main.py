#!/usr/bin/env python3
"""
AI Dev Team - Main Entry Point

This is the main entry point for the AI Dev Team multi-agent system.
Run this to start the orchestrator and begin a new project.
"""

import asyncio
import logging
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.orchestrator.main import OrchestratorAgent

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


async def main():
    """Main entry point for the AI Dev Team system."""
    logger.info("🚀 Starting AI Dev Team - Multi-Agent Software Development Company")
    
    try:
        # Initialize the orchestrator
        orchestrator = OrchestratorAgent()
        
        # Activate the orchestrator
        await orchestrator.activate()
        
        logger.info("✅ AI Dev Team system initialized successfully")
        logger.info("📋 Available agents:")
        for agent_name, agent in orchestrator.agents.items():
            logger.info(f"  - {agent.name} ({agent.role})")
        
        # Example project request
        example_project = {
            "id": "example_001",
            "title": "AI-Powered Task Management App",
            "description": "A modern web application for AI-assisted task management with team collaboration features",
            "requirements": [
                "User authentication and authorization",
                "Task creation and assignment",
                "AI-powered task suggestions",
                "Team collaboration features",
                "Real-time notifications",
                "Mobile-responsive design"
            ]
        }
        
        logger.info(f"🎯 Processing example project: {example_project['title']}")
        
        # Process the project
        result = await orchestrator.process_task(example_project)
        
        logger.info(f"📊 Project processing result: {result}")
        
    except Exception as e:
        logger.error(f"❌ Error starting AI Dev Team system: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
