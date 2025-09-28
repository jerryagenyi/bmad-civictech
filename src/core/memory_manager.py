# AI Dev Team - Memory Management System
# Implements the Agent Memory Architecture:
# ├── 📁 Project memories → GitHub repo (./ai-memories/)
# ├── 🗄️ Cross-project learnings → Supabase
# ├── ⚙️ Agent preferences → Supabase  
# └── 🤝 Collaboration patterns → Supabase

import json
import os
from datetime import datetime
from typing import Dict, Any, List, Optional
from pathlib import Path
import asyncio
import logging

logger = logging.getLogger(__name__)

class MemoryManager:
    """
    Manages agent memories across different storage locations.
    
    Storage Strategy:
    - Project memories: Local files (committed to GitHub)
    - Cross-project learnings: Supabase database
    - Agent preferences: Supabase database
    - Collaboration patterns: Supabase database
    """
    
    def __init__(self, project_root: str, supabase_client=None):
        self.project_root = Path(project_root)
        self.memories_dir = self.project_root / "ai-memories"
        self.supabase = supabase_client
        
        # Ensure memories directory exists
        self.memories_dir.mkdir(exist_ok=True)
        
        # Create subdirectories for different memory types
        (self.memories_dir / "project").mkdir(exist_ok=True)
        (self.memories_dir / "sessions").mkdir(exist_ok=True)
        (self.memories_dir / "decisions").mkdir(exist_ok=True)
    
    # ========================================================================
    # PROJECT MEMORIES (Local Files → GitHub)
    # ========================================================================
    
    async def save_project_memory(
        self, 
        agent_name: str, 
        memory_type: str, 
        content: Dict[str, Any],
        project_id: Optional[str] = None
    ) -> str:
        """
        Save project-specific memory to local file (will be committed to GitHub).
        
        Args:
            agent_name: Name of the agent
            memory_type: Type of memory (learning, decision, insight, etc.)
            content: Memory content
            project_id: Optional project identifier
            
        Returns:
            Path to saved memory file
        """
        timestamp = datetime.now().isoformat()
        project_id = project_id or "current"
        
        memory_data = {
            "agent": agent_name,
            "type": memory_type,
            "timestamp": timestamp,
            "project_id": project_id,
            "content": content
        }
        
        # Create filename: agent_type_timestamp.json
        filename = f"{agent_name}_{memory_type}_{timestamp.replace(':', '-')}.json"
        filepath = self.memories_dir / "project" / filename
        
        # Save to local file
        with open(filepath, 'w') as f:
            json.dump(memory_data, f, indent=2)
        
        logger.info(f"Saved project memory: {filepath}")
        return str(filepath)
    
    async def load_project_memories(
        self, 
        agent_name: Optional[str] = None,
        memory_type: Optional[str] = None,
        project_id: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Load project memories from local files."""
        memories = []
        project_dir = self.memories_dir / "project"
        
        if not project_dir.exists():
            return memories
        
        for filepath in project_dir.glob("*.json"):
            try:
                with open(filepath, 'r') as f:
                    memory = json.load(f)
                
                # Filter by criteria
                if agent_name and memory.get("agent") != agent_name:
                    continue
                if memory_type and memory.get("type") != memory_type:
                    continue
                if project_id and memory.get("project_id") != project_id:
                    continue
                
                memories.append(memory)
            except Exception as e:
                logger.error(f"Error loading memory from {filepath}: {e}")
        
        return sorted(memories, key=lambda x: x.get("timestamp", ""))
    
    # ========================================================================
    # CROSS-PROJECT LEARNINGS (Supabase)
    # ========================================================================
    
    async def save_cross_project_learning(
        self,
        agent_name: str,
        learning: str,
        context: str,
        tags: List[str] = None
    ) -> bool:
        """Save learning that applies across projects to Supabase."""
        if not self.supabase:
            logger.warning("Supabase client not available")
            return False
        
        try:
            data = {
                "agent_name": agent_name,
                "learning": learning,
                "context": context,
                "tags": tags or [],
                "created_at": datetime.now().isoformat()
            }
            
            result = self.supabase.table("agent_learnings").insert(data).execute()
            logger.info(f"Saved cross-project learning for {agent_name}")
            return True
            
        except Exception as e:
            logger.error(f"Error saving cross-project learning: {e}")
            return False
    
    async def get_cross_project_learnings(
        self,
        agent_name: str,
        tags: List[str] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """Get cross-project learnings from Supabase."""
        if not self.supabase:
            return []
        
        try:
            query = self.supabase.table("agent_learnings").select("*")
            query = query.eq("agent_name", agent_name)
            
            if tags:
                query = query.contains("tags", tags)
            
            result = query.order("created_at", desc=True).limit(limit).execute()
            return result.data
            
        except Exception as e:
            logger.error(f"Error getting cross-project learnings: {e}")
            return []
    
    # ========================================================================
    # AGENT PREFERENCES (Supabase)
    # ========================================================================
    
    async def save_agent_preference(
        self,
        agent_name: str,
        preference_key: str,
        preference_value: Any
    ) -> bool:
        """Save agent preference to Supabase."""
        if not self.supabase:
            logger.warning("Supabase client not available")
            return False
        
        try:
            data = {
                "agent_name": agent_name,
                "preference_key": preference_key,
                "preference_value": preference_value,
                "updated_at": datetime.now().isoformat()
            }
            
            # Upsert (insert or update)
            result = self.supabase.table("agent_preferences").upsert(
                data, 
                on_conflict="agent_name,preference_key"
            ).execute()
            
            logger.info(f"Saved preference {preference_key} for {agent_name}")
            return True
            
        except Exception as e:
            logger.error(f"Error saving agent preference: {e}")
            return False
    
    async def get_agent_preferences(self, agent_name: str) -> Dict[str, Any]:
        """Get all preferences for an agent from Supabase."""
        if not self.supabase:
            return {}
        
        try:
            result = self.supabase.table("agent_preferences").select("*").eq(
                "agent_name", agent_name
            ).execute()
            
            preferences = {}
            for row in result.data:
                preferences[row["preference_key"]] = row["preference_value"]
            
            return preferences
            
        except Exception as e:
            logger.error(f"Error getting agent preferences: {e}")
            return {}
    
    # ========================================================================
    # COLLABORATION PATTERNS (Supabase)
    # ========================================================================
    
    async def record_collaboration(
        self,
        agent_from: str,
        agent_to: str,
        interaction_type: str,
        success: bool,
        context: str = ""
    ) -> bool:
        """Record collaboration pattern to Supabase."""
        if not self.supabase:
            logger.warning("Supabase client not available")
            return False
        
        try:
            data = {
                "agent_from": agent_from,
                "agent_to": agent_to,
                "interaction_type": interaction_type,
                "success": success,
                "context": context,
                "timestamp": datetime.now().isoformat()
            }
            
            result = self.supabase.table("collaboration_patterns").insert(data).execute()
            logger.info(f"Recorded collaboration: {agent_from} → {agent_to}")
            return True
            
        except Exception as e:
            logger.error(f"Error recording collaboration: {e}")
            return False
    
    async def get_collaboration_patterns(
        self,
        agent_name: str,
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """Get collaboration patterns for an agent from Supabase."""
        if not self.supabase:
            return []
        
        try:
            # Get patterns where agent is involved (either from or to)
            result = self.supabase.table("collaboration_patterns").select("*").or_(
                f"agent_from.eq.{agent_name},agent_to.eq.{agent_name}"
            ).order("timestamp", desc=True).limit(limit).execute()
            
            return result.data
            
        except Exception as e:
            logger.error(f"Error getting collaboration patterns: {e}")
            return []
    
    # ========================================================================
    # UTILITY METHODS
    # ========================================================================
    
    async def cleanup_old_memories(self, days_old: int = 90) -> int:
        """Clean up old project memories (keep recent ones)."""
        cutoff_date = datetime.now().timestamp() - (days_old * 24 * 60 * 60)
        cleaned_count = 0
        
        project_dir = self.memories_dir / "project"
        if not project_dir.exists():
            return 0
        
        for filepath in project_dir.glob("*.json"):
            if filepath.stat().st_mtime < cutoff_date:
                try:
                    filepath.unlink()
                    cleaned_count += 1
                    logger.info(f"Cleaned up old memory: {filepath}")
                except Exception as e:
                    logger.error(f"Error cleaning up {filepath}: {e}")
        
        return cleaned_count
    
    def get_memory_stats(self) -> Dict[str, Any]:
        """Get statistics about stored memories."""
        stats = {
            "project_memories": 0,
            "memory_types": set(),
            "agents_with_memories": set(),
            "total_size_mb": 0
        }
        
        project_dir = self.memories_dir / "project"
        if project_dir.exists():
            for filepath in project_dir.glob("*.json"):
                try:
                    stats["project_memories"] += 1
                    stats["total_size_mb"] += filepath.stat().st_size / (1024 * 1024)
                    
                    with open(filepath, 'r') as f:
                        memory = json.load(f)
                        stats["memory_types"].add(memory.get("type", "unknown"))
                        stats["agents_with_memories"].add(memory.get("agent", "unknown"))
                        
                except Exception as e:
                    logger.error(f"Error reading memory stats from {filepath}: {e}")
        
        # Convert sets to lists for JSON serialization
        stats["memory_types"] = list(stats["memory_types"])
        stats["agents_with_memories"] = list(stats["agents_with_memories"])
        stats["total_size_mb"] = round(stats["total_size_mb"], 2)
        
        return stats

# Global memory manager instance
_memory_manager = None

def get_memory_manager(project_root: str = ".", supabase_client=None) -> MemoryManager:
    """Get the global memory manager instance."""
    global _memory_manager
    if _memory_manager is None:
        _memory_manager = MemoryManager(project_root, supabase_client)
    return _memory_manager
