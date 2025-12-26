"""
AI Dev Team - Multi-Agent Software Development Company

This module contains all the specialised agents that work together
to simulate a complete software development company.
"""

from .orchestrator import OrchestratorAgent
from .researcher import ResearchAgent
from .product_manager import ProductManagerAgent
from .devops import DevOpsAgent
from .code_reviewer import CodeReviewAgent
from .task_manager import TaskManagerAgent
from .documentation import DocumentationAgent

__all__ = [
    "OrchestratorAgent",
    "ResearchAgent", 
    "ProductManagerAgent",
    "DevOpsAgent",
    "CodeReviewAgent",
    "TaskManagerAgent",
    "DocumentationAgent"
]
