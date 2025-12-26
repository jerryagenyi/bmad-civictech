"""
Supabase Integration for Agent Memory Storage

Provides persistent memory storage for agents across projects,
enabling learning and knowledge retention.
"""

import asyncio
import json
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from supabase import create_client, Client
from pydantic import BaseModel, Field
import logging

logger = logging.getLogger(__name__)


class AgentMemory(BaseModel):
    """Agent memory structure for persistent storage."""
    id: Optional[str] = None
    agent_name: str
    project_id: str
    memory_type: str  # 'learning', 'preference', 'collaboration', 'insight'
    content: Dict[str, Any]
    created_at: datetime = Field(default_factory=datetime.now)
    expires_at: Optional[datetime] = None
    importance: int = 1  # 1=low, 2=medium, 3=high, 4=critical


class SupabaseMemoryManager:
    """
    Manages agent memories using Supabase for persistent storage.
    
    Features:
    - Cross-project knowledge retention
    - Automatic memory expiration
    - Memory importance scoring
    - Project-specific memory isolation
    """
    
    def __init__(self, supabase_url: str, supabase_key: str):
        self.client: Client = create_client(supabase_url, supabase_key)
        self.table_name = "agent_memories"
    
    async def store_memory(self, memory: AgentMemory) -> str:
        """Store an agent memory in Supabase."""
        try:
            # Convert to dict for Supabase
            memory_data = memory.dict()
            memory_data['created_at'] = memory.created_at.isoformat()
            if memory.expires_at:
                memory_data['expires_at'] = memory.expires_at.isoformat()
            
            # Insert into Supabase
            result = self.client.table(self.table_name).insert(memory_data).execute()
            
            if result.data:
                memory_id = result.data[0]['id']
                logger.info(f"Stored memory for {memory.agent_name}: {memory_id}")
                return memory_id
            else:
                raise Exception("Failed to store memory")
                
        except Exception as e:
            logger.error(f"Error storing memory: {e}")
            raise
    
    async def get_memories(
        self, 
        agent_name: str, 
        project_id: Optional[str] = None,
        memory_type: Optional[str] = None,
        limit: int = 50
    ) -> List[AgentMemory]:
        """Retrieve agent memories with optional filtering."""
        try:
            query = self.client.table(self.table_name).select("*")
            
            # Filter by agent
            query = query.eq("agent_name", agent_name)
            
            # Filter by project if specified
            if project_id:
                query = query.eq("project_id", project_id)
            
            # Filter by memory type if specified
            if memory_type:
                query = query.eq("memory_type", memory_type)
            
            # Order by importance and recency
            query = query.order("importance", desc=True).order("created_at", desc=True)
            
            # Limit results
            query = query.limit(limit)
            
            result = query.execute()
            
            memories = []
            for row in result.data:
                # Convert back to AgentMemory object
                memory = AgentMemory(
                    id=row['id'],
                    agent_name=row['agent_name'],
                    project_id=row['project_id'],
                    memory_type=row['memory_type'],
                    content=row['content'],
                    created_at=datetime.fromisoformat(row['created_at']),
                    expires_at=datetime.fromisoformat(row['expires_at']) if row['expires_at'] else None,
                    importance=row['importance']
                )
                memories.append(memory)
            
            logger.info(f"Retrieved {len(memories)} memories for {agent_name}")
            return memories
            
        except Exception as e:
            logger.error(f"Error retrieving memories: {e}")
            return []
    
    async def update_memory(self, memory_id: str, updates: Dict[str, Any]) -> bool:
        """Update an existing memory."""
        try:
            result = self.client.table(self.table_name).update(updates).eq("id", memory_id).execute()
            return len(result.data) > 0
        except Exception as e:
            logger.error(f"Error updating memory: {e}")
            return False
    
    async def delete_memory(self, memory_id: str) -> bool:
        """Delete a memory by ID."""
        try:
            result = self.client.table(self.table_name).delete().eq("id", memory_id).execute()
            return len(result.data) > 0
        except Exception as e:
            logger.error(f"Error deleting memory: {e}")
            return False
    
    async def cleanup_expired_memories(self) -> int:
        """Remove expired memories."""
        try:
            now = datetime.now().isoformat()
            result = self.client.table(self.table_name).delete().lt("expires_at", now).execute()
            deleted_count = len(result.data)
            logger.info(f"Cleaned up {deleted_count} expired memories")
            return deleted_count
        except Exception as e:
            logger.error(f"Error cleaning up expired memories: {e}")
            return 0
    
    async def get_project_summary(self, project_id: str) -> Dict[str, Any]:
        """Get a summary of all agent memories for a project."""
        try:
            result = self.client.table(self.table_name).select("*").eq("project_id", project_id).execute()
            
            summary = {
                "project_id": project_id,
                "total_memories": len(result.data),
                "agents": {},
                "memory_types": {},
                "recent_insights": []
            }
            
            for row in result.data:
                agent = row['agent_name']
                memory_type = row['memory_type']
                
                # Count by agent
                if agent not in summary["agents"]:
                    summary["agents"][agent] = 0
                summary["agents"][agent] += 1
                
                # Count by memory type
                if memory_type not in summary["memory_types"]:
                    summary["memory_types"][memory_type] = 0
                summary["memory_types"][memory_type] += 1
                
                # Collect high-importance insights
                if row['importance'] >= 3 and memory_type == 'insight':
                    summary["recent_insights"].append({
                        "agent": agent,
                        "content": row['content'],
                        "created_at": row['created_at']
                    })
            
            return summary
            
        except Exception as e:
            logger.error(f"Error getting project summary: {e}")
            return {"project_id": project_id, "error": str(e)}
    
    async def export_project_memories(self, project_id: str) -> Dict[str, Any]:
        """Export all memories for a project (for GitHub commit)."""
        try:
            result = self.client.table(self.table_name).select("*").eq("project_id", project_id).execute()
            
            export_data = {
                "project_id": project_id,
                "exported_at": datetime.now().isoformat(),
                "memories": []
            }
            
            for row in result.data:
                export_data["memories"].append({
                    "agent_name": row['agent_name'],
                    "memory_type": row['memory_type'],
                    "content": row['content'],
                    "importance": row['importance'],
                    "created_at": row['created_at']
                })
            
            return export_data
            
        except Exception as e:
            logger.error(f"Error exporting project memories: {e}")
            return {"error": str(e)}


# Example usage and setup
async def setup_supabase_tables(supabase_client: Client):
    """Set up the required tables in Supabase."""
    
    # SQL to create the agent_memories table
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS agent_memories (
        id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
        agent_name TEXT NOT NULL,
        project_id TEXT NOT NULL,
        memory_type TEXT NOT NULL,
        content JSONB NOT NULL,
        created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
        expires_at TIMESTAMP WITH TIME ZONE,
        importance INTEGER DEFAULT 1,
        INDEX idx_agent_project (agent_name, project_id),
        INDEX idx_memory_type (memory_type),
        INDEX idx_importance (importance),
        INDEX idx_expires_at (expires_at)
    );
    """
    
    try:
        # Note: This would need to be run in Supabase SQL editor
        # or via a migration script
        logger.info("Table creation SQL prepared. Run this in Supabase SQL editor:")
        logger.info(create_table_sql)
        return True
    except Exception as e:
        logger.error(f"Error setting up tables: {e}")
        return False
