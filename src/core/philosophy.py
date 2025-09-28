"""
AI Dev Team - Core Philosophy

The fundamental principles that guide all agents in the development process.
Every agent must internalize and apply these principles in all decisions.
"""

from typing import Dict, Any, List
from enum import Enum
from pydantic import BaseModel


class PriorityLevel(Enum):
    """Priority levels for tasks and features."""
    CRITICAL = 1    # Blocking issues, security vulnerabilities
    HIGH = 2        # Core functionality, user-facing features
    MEDIUM = 3      # Important improvements, nice-to-have features
    LOW = 4         # Future enhancements, optimizations


class CorePhilosophy(BaseModel):
    """
    Core philosophy that all agents must follow.
    
    This philosophy ensures consistent decision-making across all agents
    and maintains focus on essential functionality over nice-to-have features.
    """
    
    # Primary Principles
    need_to_have_over_nice_to_have: bool = True
    user_value_first: bool = True
    security_by_design: bool = True
    maintainability_over_cleverness: bool = True
    
    # Development Principles
    principles: Dict[str, str] = {
        "simplicity": "Choose simple solutions over complex ones",
        "clarity": "Code should be self-documenting and clear",
        "reliability": "Stability over features",
        "efficiency": "Optimize for performance, not just functionality",
        "collaboration": "Work together, not in isolation",
        "learning": "Learn from each project and improve",
        "focus": "Complete one thing well before starting another"
    }
    
    # Decision Framework
    decision_criteria: List[str] = [
        "Does this solve a real user problem?",
        "Is this the simplest solution that works?",
        "Can we maintain this long-term?",
        "Does this add unnecessary complexity?",
        "Is this secure by default?",
        "Can other agents understand this?",
        "Does this align with project goals?"
    ]
    
    # Quality Standards
    quality_standards: Dict[str, Any] = {
        "code_review": "All code must be reviewed before merging",
        "testing": "Critical paths must have tests",
        "documentation": "Complex logic must be documented",
        "security": "Security considerations in every decision",
        "performance": "Consider performance implications",
        "accessibility": "Ensure accessibility where applicable"
    }
    
    # Communication Standards
    communication_standards: Dict[str, str] = {
        "clarity": "Be clear and specific in all communications",
        "context": "Provide sufficient context for decisions",
        "collaboration": "Share knowledge and learnings",
        "escalation": "Escalate issues promptly and with context",
        "feedback": "Provide constructive feedback",
        "learning": "Share insights and improvements"
    }


class AgentPhilosophy:
    """
    Agent-specific philosophy implementation.
    
    Each agent should instantiate this and apply the core philosophy
    to their specific domain and responsibilities.
    """
    
    def __init__(self, agent_name: str, domain: str):
        self.agent_name = agent_name
        self.domain = domain
        self.philosophy = CorePhilosophy()
    
    def evaluate_decision(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """
        Evaluate a decision against the core philosophy.
        
        Returns:
            Dict with evaluation results and recommendations
        """
        evaluation = {
            "decision": decision,
            "philosophy_alignment": {},
            "recommendations": [],
            "priority": PriorityLevel.MEDIUM,
            "approved": True
        }
        
        # Check against decision criteria
        for criterion in self.philosophy.decision_criteria:
            alignment = self._check_criterion_alignment(decision, criterion)
            evaluation["philosophy_alignment"][criterion] = alignment
            
            if not alignment["aligned"]:
                evaluation["recommendations"].append(alignment["suggestion"])
                evaluation["approved"] = False
        
        # Determine priority
        evaluation["priority"] = self._determine_priority(decision)
        
        return evaluation
    
    def _check_criterion_alignment(self, decision: Dict[str, Any], criterion: str) -> Dict[str, Any]:
        """Check if a decision aligns with a specific criterion."""
        # This would contain agent-specific logic for each criterion
        # For now, return a template structure
        return {
            "aligned": True,  # Would be determined by actual logic
            "reasoning": f"Decision aligns with {criterion}",
            "suggestion": None
        }
    
    def _determine_priority(self, decision: Dict[str, Any]) -> PriorityLevel:
        """Determine the priority level of a decision."""
        # Logic to determine priority based on decision content
        if decision.get("security_impact"):
            return PriorityLevel.CRITICAL
        elif decision.get("user_facing"):
            return PriorityLevel.HIGH
        elif decision.get("optimization"):
            return PriorityLevel.MEDIUM
        else:
            return PriorityLevel.LOW
    
    def get_philosophy_guidance(self, context: str) -> str:
        """
        Get philosophy guidance for a specific context.
        
        Args:
            context: The context or situation needing guidance
            
        Returns:
            Philosophy-based guidance for the context
        """
        guidance = f"""
        As {self.agent_name} working in {self.domain}, remember:
        
        Core Principles:
        - Need-to-have over nice-to-have: {self.philosophy.need_to_have_over_nice_to_have}
        - User value first: {self.philosophy.user_value_first}
        - Security by design: {self.philosophy.security_by_design}
        - Maintainability over cleverness: {self.philosophy.maintainability_over_cleverness}
        
        Key Principles for {self.domain}:
        {self._get_domain_specific_principles()}
        
        Context: {context}
        
        Apply these principles to guide your decisions and actions.
        """
        
        return guidance
    
    def _get_domain_specific_principles(self) -> str:
        """Get domain-specific principles for this agent."""
        domain_principles = {
            "orchestration": "Coordinate effectively, delegate appropriately, maintain oversight",
            "research": "Gather accurate information, verify sources, provide context",
            "product_management": "Focus on user value, prioritize features, communicate clearly",
            "devops": "Automate everything, monitor continuously, fail safely",
            "code_review": "Maintain quality, catch issues early, mentor through feedback",
            "task_management": "Break down complex tasks, track progress, identify blockers",
            "documentation": "Write for the user, keep it current, make it findable"
        }
        
        return domain_principles.get(self.domain, "Apply general principles with domain expertise")


# Global philosophy instance for all agents
CORE_PHILOSOPHY = CorePhilosophy()

# Agent-specific philosophy instances
AGENT_PHILOSOPHIES = {
    "orchestrator": AgentPhilosophy("Orchestrator", "orchestration"),
    "researcher": AgentPhilosophy("Research Agent", "research"),
    "product_manager": AgentPhilosophy("Product Manager", "product_management"),
    "devops": AgentPhilosophy("DevOps Agent", "devops"),
    "code_reviewer": AgentPhilosophy("Code Reviewer", "code_review"),
    "task_manager": AgentPhilosophy("Task Manager", "task_management"),
    "documentation": AgentPhilosophy("Documentation Agent", "documentation")
}


def get_agent_philosophy(agent_name: str) -> AgentPhilosophy:
    """Get the philosophy instance for a specific agent."""
    return AGENT_PHILOSOPHIES.get(agent_name, AgentPhilosophy("Unknown", "general"))


def apply_philosophy_to_decision(agent_name: str, decision: Dict[str, Any]) -> Dict[str, Any]:
    """Apply philosophy to a decision for any agent."""
    philosophy = get_agent_philosophy(agent_name)
    return philosophy.evaluate_decision(decision)


def get_philosophy_guidance(agent_name: str, context: str) -> str:
    """Get philosophy guidance for any agent in a specific context."""
    philosophy = get_agent_philosophy(agent_name)
    return philosophy.get_philosophy_guidance(context)
