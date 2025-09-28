"""
Orchestrator Agent - The Senior Software Engineer who coordinates all other agents.

This is the central agent that manages the entire development process,
delegating tasks to specialist agents and ensuring project success.
"""

import asyncio
import logging
from typing import Dict, Any, List
from datetime import datetime

from ..agents.base_agent import BaseAgent, AgentCapabilities, AgentMessage
from ..agents.researcher import ResearchAgent
from ..agents.product_manager import ProductManagerAgent
from ..agents.devops import DevOpsAgent
from ..agents.code_reviewer import CodeReviewAgent
from ..agents.task_manager import TaskManagerAgent
from ..agents.documentation import DocumentationAgent

logger = logging.getLogger(__name__)


class OrchestratorAgent(BaseAgent):
    """
    The Orchestrator Agent - Senior Software Engineer with 30 years experience.
    
    Coordinates all other agents and ensures project success through
    strategic planning, task delegation, and quality oversight.
    """
    
    def __init__(self, llm_client: Any = None):
        capabilities = AgentCapabilities(
            can_read_code=True,
            can_write_code=True,
            can_review_code=True,
            can_manage_tasks=True,
            can_research=True,
            can_plan=True,
            can_document=True,
            can_deploy=True
        )
        
        super().__init__(
            name="Orchestrator",
            role="Senior Software Engineer",
            capabilities=capabilities,
            llm_client=llm_client
        )
        
        # Initialize specialist agents
        self.agents = {
            "researcher": ResearchAgent(llm_client),
            "product_manager": ProductManagerAgent(llm_client),
            "devops": DevOpsAgent(llm_client),
            "code_reviewer": CodeReviewAgent(llm_client),
            "task_manager": TaskManagerAgent(llm_client),
            "documentation": DocumentationAgent(llm_client)
        }
        
        self.current_project = None
        self.project_phases = [
            "research",
            "planning", 
            "development",
            "testing",
            "deployment",
            "documentation"
        ]
        self.current_phase = None
    
    async def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a high-level project request.
        
        Takes an idea and coordinates the entire development process.
        """
        logger.info(f"Orchestrator processing task: {task.get('title', 'Untitled')}")
        
        try:
            # Initialize project
            self.current_project = {
                "id": task.get("id", f"project_{datetime.now().strftime('%Y%m%d_%H%M%S')}"),
                "title": task.get("title", "Untitled Project"),
                "description": task.get("description", ""),
                "requirements": task.get("requirements", []),
                "status": "initializing",
                "created_at": datetime.now(),
                "phases": {}
            }
            
            # Start with research phase
            await self._start_phase("research", task)
            
            return {
                "status": "success",
                "message": f"Project '{self.current_project['title']}' initialized",
                "project_id": self.current_project["id"],
                "current_phase": "research"
            }
            
        except Exception as e:
            logger.error(f"Error processing task: {e}")
            return {
                "status": "error",
                "message": str(e)
            }
    
    async def collaborate(self, message: AgentMessage) -> AgentMessage:
        """Handle messages from other agents."""
        logger.info(f"Orchestrator received {message.message_type} from {message.sender}")
        
        if message.message_type == "phase_complete":
            await self._handle_phase_completion(message)
        elif message.message_type == "task_complete":
            await self._handle_task_completion(message)
        elif message.message_type == "issue_escalation":
            await self._handle_issue_escalation(message)
        
        return await self.send_message(
            recipient=message.sender,
            message_type="acknowledgment",
            content={"status": "received"}
        )
    
    async def _start_phase(self, phase: str, context: Dict[str, Any]) -> None:
        """Start a new project phase."""
        logger.info(f"Starting phase: {phase}")
        self.current_phase = phase
        
        if phase == "research":
            await self._delegate_to_researcher(context)
        elif phase == "planning":
            await self._delegate_to_product_manager(context)
        elif phase == "development":
            await self._delegate_to_devops(context)
        elif phase == "testing":
            await self._delegate_to_code_reviewer(context)
        elif phase == "deployment":
            await self._delegate_to_devops(context)
        elif phase == "documentation":
            await self._delegate_to_documentation(context)
    
    async def _delegate_to_researcher(self, context: Dict[str, Any]) -> None:
        """Delegate research tasks to the Research Agent."""
        research_task = {
            "type": "market_research",
            "project": self.current_project,
            "requirements": context.get("requirements", []),
            "deadline": self._calculate_deadline(hours=2)
        }
        
        await self.agents["researcher"].process_task(research_task)
    
    async def _delegate_to_product_manager(self, context: Dict[str, Any]) -> None:
        """Delegate planning tasks to the Product Manager Agent."""
        planning_task = {
            "type": "create_prd",
            "project": self.current_project,
            "research_data": context.get("research_data", {}),
            "deadline": self._calculate_deadline(hours=4)
        }
        
        await self.agents["product_manager"].process_task(planning_task)
    
    async def _delegate_to_devops(self, context: Dict[str, Any]) -> None:
        """Delegate development tasks to the DevOps Agent."""
        dev_task = {
            "type": "setup_project",
            "project": self.current_project,
            "specifications": context.get("specifications", {}),
            "deadline": self._calculate_deadline(hours=6)
        }
        
        await self.agents["devops"].process_task(dev_task)
    
    async def _delegate_to_code_reviewer(self, context: Dict[str, Any]) -> None:
        """Delegate testing tasks to the Code Review Agent."""
        review_task = {
            "type": "quality_assurance",
            "project": self.current_project,
            "code": context.get("code", {}),
            "deadline": self._calculate_deadline(hours=2)
        }
        
        await self.agents["code_reviewer"].process_task(review_task)
    
    async def _delegate_to_documentation(self, context: Dict[str, Any]) -> None:
        """Delegate documentation tasks to the Documentation Agent."""
        doc_task = {
            "type": "create_documentation",
            "project": self.current_project,
            "artifacts": context.get("artifacts", {}),
            "deadline": self._calculate_deadline(hours=3)
        }
        
        await self.agents["documentation"].process_task(doc_task)
    
    async def _handle_phase_completion(self, message: AgentMessage) -> None:
        """Handle completion of a project phase."""
        phase = message.content.get("phase")
        results = message.content.get("results", {})
        
        logger.info(f"Phase {phase} completed by {message.sender}")
        
        # Store phase results
        self.current_project["phases"][phase] = {
            "completed_at": datetime.now(),
            "results": results,
            "agent": message.sender
        }
        
        # Move to next phase
        await self._move_to_next_phase()
    
    async def _handle_task_completion(self, message: AgentMessage) -> None:
        """Handle completion of individual tasks."""
        task_id = message.content.get("task_id")
        results = message.content.get("results", {})
        
        logger.info(f"Task {task_id} completed by {message.sender}")
        
        # Update project status
        if "completed_tasks" not in self.current_project:
            self.current_project["completed_tasks"] = []
        
        self.current_project["completed_tasks"].append({
            "task_id": task_id,
            "completed_at": datetime.now(),
            "agent": message.sender,
            "results": results
        })
    
    async def _handle_issue_escalation(self, message: AgentMessage) -> None:
        """Handle issues escalated by other agents."""
        issue = message.content.get("issue", {})
        
        logger.warning(f"Issue escalated by {message.sender}: {issue.get('description', 'No description')}")
        
        # Determine resolution strategy
        if issue.get("severity") == "critical":
            await self._handle_critical_issue(issue)
        else:
            await self._handle_standard_issue(issue)
    
    async def _move_to_next_phase(self) -> None:
        """Move to the next project phase."""
        current_index = self.project_phases.index(self.current_phase)
        
        if current_index < len(self.project_phases) - 1:
            next_phase = self.project_phases[current_index + 1]
            await self._start_phase(next_phase, self.current_project)
        else:
            # Project complete
            await self._complete_project()
    
    async def _complete_project(self) -> None:
        """Mark project as complete."""
        self.current_project["status"] = "completed"
        self.current_project["completed_at"] = datetime.now()
        
        logger.info(f"Project '{self.current_project['title']}' completed successfully!")
        
        # Generate final report
        await self._generate_project_report()
    
    async def _generate_project_report(self) -> None:
        """Generate a comprehensive project completion report."""
        report = {
            "project_id": self.current_project["id"],
            "title": self.current_project["title"],
            "status": "completed",
            "duration": (datetime.now() - self.current_project["created_at"]).total_seconds(),
            "phases_completed": len(self.current_project["phases"]),
            "tasks_completed": len(self.current_project.get("completed_tasks", [])),
            "summary": "Project completed successfully with all phases and tasks finished."
        }
        
        logger.info(f"Project Report: {report}")
    
    def _calculate_deadline(self, hours: int) -> datetime:
        """Calculate deadline for a task."""
        return datetime.now().replace(hour=datetime.now().hour + hours)
    
    async def _handle_critical_issue(self, issue: Dict[str, Any]) -> None:
        """Handle critical issues that require immediate attention."""
        logger.critical(f"Handling critical issue: {issue}")
        # Implement critical issue resolution logic
    
    async def _handle_standard_issue(self, issue: Dict[str, Any]) -> None:
        """Handle standard issues."""
        logger.info(f"Handling standard issue: {issue}")
        # Implement standard issue resolution logic
