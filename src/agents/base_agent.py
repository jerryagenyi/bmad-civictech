"""
Base Agent Class for AI Dev Team

All agents inherit from this base class to ensure consistent
interface and shared functionality.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field
from datetime import datetime
import asyncio
import logging

from ..core.philosophy import get_agent_philosophy, apply_philosophy_to_decision
from ..integrations.llm_client import AgentLLMClient

logger = logging.getLogger(__name__)


class AgentMessage(BaseModel):
    """Standard message format for agent communication."""
    sender: str
    recipient: str
    message_type: str
    content: Dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.now)
    priority: int = 1  # 1=low, 2=medium, 3=high, 4=critical


class AgentCapabilities(BaseModel):
    """Define what an agent can do."""
    can_read_code: bool = False
    can_write_code: bool = False
    can_review_code: bool = False
    can_manage_tasks: bool = False
    can_research: bool = False
    can_plan: bool = False
    can_document: bool = False
    can_deploy: bool = False


class BaseAgent(ABC):
    """
    Base class for all AI agents in the development team.
    
    Provides common functionality and enforces consistent interface.
    """
    
    def __init__(
        self,
        name: str,
        role: str,
        capabilities: AgentCapabilities,
        llm_client: Any = None,
        tools: List[Any] = None
    ):
        self.name = name
        self.role = role
        self.capabilities = capabilities
        self.llm_client = llm_client
        self.tools = tools or []
        self.message_queue: List[AgentMessage] = []
        self.is_active = False
        
        # Initialize philosophy for this agent
        self.philosophy = get_agent_philosophy(name.lower().replace(" ", "_"))
        
        # Initialize LLM client for this agent
        self.llm_client = AgentLLMClient(name.lower().replace(" ", "_"))
        
    @abstractmethod
    async def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a task assigned to this agent.
        
        Args:
            task: Task details including requirements, context, etc.
            
        Returns:
            Task results including status, output, and next steps
        """
        pass
    
    @abstractmethod
    async def collaborate(self, message: AgentMessage) -> AgentMessage:
        """
        Handle collaboration with other agents.
        
        Args:
            message: Message from another agent
            
        Returns:
            Response message
        """
        pass
    
    async def send_message(
        self, 
        recipient: str, 
        message_type: str, 
        content: Dict[str, Any],
        priority: int = 1
    ) -> AgentMessage:
        """Send a message to another agent."""
        message = AgentMessage(
            sender=self.name,
            recipient=recipient,
            message_type=message_type,
            content=content,
            priority=priority
        )
        
        logger.info(f"{self.name} sending {message_type} to {recipient}")
        return message
    
    async def receive_message(self, message: AgentMessage) -> None:
        """Receive and queue a message from another agent."""
        self.message_queue.append(message)
        logger.info(f"{self.name} received {message.message_type} from {message.sender}")
    
    async def get_next_message(self) -> Optional[AgentMessage]:
        """Get the next message from the queue (FIFO with priority)."""
        if not self.message_queue:
            return None
            
        # Sort by priority (highest first) then by timestamp
        self.message_queue.sort(key=lambda m: (-m.priority, m.timestamp))
        return self.message_queue.pop(0)
    
    async def activate(self) -> None:
        """Activate the agent to start processing tasks."""
        self.is_active = True
        logger.info(f"{self.name} activated")
    
    async def deactivate(self) -> None:
        """Deactivate the agent."""
        self.is_active = False
        logger.info(f"{self.name} deactivated")
    
    def get_status(self) -> Dict[str, Any]:
        """Get current agent status."""
        return {
            "name": self.name,
            "role": self.role,
            "is_active": self.is_active,
            "queue_size": len(self.message_queue),
            "capabilities": self.capabilities.dict()
        }
    
    def evaluate_decision(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """
        Evaluate a decision against the core philosophy.
        
        All agents should use this method to ensure decisions align
        with the team's core principles.
        """
        return apply_philosophy_to_decision(self.name.lower().replace(" ", "_"), decision)
    
    def get_philosophy_guidance(self, context: str) -> str:
        """
        Get philosophy guidance for a specific context.
        
        Use this method when agents need guidance on how to approach
        a situation or decision.
        """
        return self.philosophy.get_philosophy_guidance(context)
