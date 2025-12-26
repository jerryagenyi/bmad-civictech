"""
Core module for AI Dev Team

Contains fundamental components that all agents use:
- Philosophy and principles
- Common utilities
- Shared configurations
"""

from .philosophy import (
    CorePhilosophy,
    AgentPhilosophy,
    CORE_PHILOSOPHY,
    AGENT_PHILOSOPHIES,
    get_agent_philosophy,
    apply_philosophy_to_decision,
    get_philosophy_guidance
)

__all__ = [
    "CorePhilosophy",
    "AgentPhilosophy", 
    "CORE_PHILOSOPHY",
    "AGENT_PHILOSOPHIES",
    "get_agent_philosophy",
    "apply_philosophy_to_decision",
    "get_philosophy_guidance"
]
