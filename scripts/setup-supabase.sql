-- AI Dev Team - Supabase Table Setup
-- Creates the required tables for agent memory storage

-- Enable necessary extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Agent memories table
CREATE TABLE IF NOT EXISTS agent_memories (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    agent_name TEXT NOT NULL,
    project_id TEXT NOT NULL,
    memory_type TEXT NOT NULL CHECK (memory_type IN ('learning', 'preference', 'collaboration', 'insight', 'decision', 'outcome')),
    content JSONB NOT NULL,
    importance INTEGER DEFAULT 1 CHECK (importance BETWEEN 1 AND 4),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    expires_at TIMESTAMP WITH TIME ZONE,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_agent_memories_agent_project ON agent_memories(agent_name, project_id);
CREATE INDEX IF NOT EXISTS idx_agent_memories_type ON agent_memories(memory_type);
CREATE INDEX IF NOT EXISTS idx_agent_memories_importance ON agent_memories(importance);
CREATE INDEX IF NOT EXISTS idx_agent_memories_expires ON agent_memories(expires_at);
CREATE INDEX IF NOT EXISTS idx_agent_memories_created ON agent_memories(created_at);

-- LiteLLM logs table (for request logging)
CREATE TABLE IF NOT EXISTS litellm_logs (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    request_id TEXT,
    model TEXT,
    agent_name TEXT,
    request_data JSONB,
    response_data JSONB,
    tokens_used INTEGER,
    cost DECIMAL(10, 6),
    duration_ms INTEGER,
    status TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for LiteLLM logs
CREATE INDEX IF NOT EXISTS idx_litellm_logs_agent ON litellm_logs(agent_name);
CREATE INDEX IF NOT EXISTS idx_litellm_logs_model ON litellm_logs(model);
CREATE INDEX IF NOT EXISTS idx_litellm_logs_created ON litellm_logs(created_at);

-- Projects table (for project tracking)
CREATE TABLE IF NOT EXISTS projects (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'active' CHECK (status IN ('active', 'completed', 'paused', 'cancelled')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE,
    metadata JSONB DEFAULT '{}'::jsonb
);

-- Agent tasks table (for task tracking)
CREATE TABLE IF NOT EXISTS agent_tasks (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    project_id TEXT REFERENCES projects(id) ON DELETE CASCADE,
    agent_name TEXT NOT NULL,
    task_type TEXT NOT NULL,
    task_data JSONB NOT NULL,
    status TEXT DEFAULT 'pending' CHECK (status IN ('pending', 'in_progress', 'completed', 'failed', 'cancelled')),
    priority INTEGER DEFAULT 2 CHECK (priority BETWEEN 1 AND 4),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    result_data JSONB
);

-- Indexes for agent tasks
CREATE INDEX IF NOT EXISTS idx_agent_tasks_project ON agent_tasks(project_id);
CREATE INDEX IF NOT EXISTS idx_agent_tasks_agent ON agent_tasks(agent_name);
CREATE INDEX IF NOT EXISTS idx_agent_tasks_status ON agent_tasks(status);
CREATE INDEX IF NOT EXISTS idx_agent_tasks_priority ON agent_tasks(priority);

-- Function to automatically update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Trigger to update updated_at on agent_memories
CREATE TRIGGER update_agent_memories_updated_at 
    BEFORE UPDATE ON agent_memories 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Function to clean up expired memories
CREATE OR REPLACE FUNCTION cleanup_expired_memories()
RETURNS INTEGER AS $$
DECLARE
    deleted_count INTEGER;
BEGIN
    DELETE FROM agent_memories 
    WHERE expires_at IS NOT NULL AND expires_at < NOW();
    
    GET DIAGNOSTICS deleted_count = ROW_COUNT;
    RETURN deleted_count;
END;
$$ LANGUAGE plpgsql;

-- Function to get agent memory summary
CREATE OR REPLACE FUNCTION get_agent_memory_summary(
    p_agent_name TEXT,
    p_project_id TEXT DEFAULT NULL
)
RETURNS TABLE (
    memory_type TEXT,
    count BIGINT,
    latest_memory TIMESTAMP WITH TIME ZONE,
    avg_importance NUMERIC
) AS $$
BEGIN
    RETURN QUERY
    SELECT 
        am.memory_type,
        COUNT(*) as count,
        MAX(am.created_at) as latest_memory,
        AVG(am.importance) as avg_importance
    FROM agent_memories am
    WHERE am.agent_name = p_agent_name
    AND (p_project_id IS NULL OR am.project_id = p_project_id)
    GROUP BY am.memory_type
    ORDER BY count DESC;
END;
$$ LANGUAGE plpgsql;

-- Function to export project memories
CREATE OR REPLACE FUNCTION export_project_memories(p_project_id TEXT)
RETURNS JSONB AS $$
DECLARE
    result JSONB;
BEGIN
    SELECT jsonb_build_object(
        'project_id', p_project_id,
        'exported_at', NOW(),
        'memories', jsonb_agg(
            jsonb_build_object(
                'id', id,
                'agent_name', agent_name,
                'memory_type', memory_type,
                'content', content,
                'importance', importance,
                'created_at', created_at
            )
        )
    )
    INTO result
    FROM agent_memories
    WHERE project_id = p_project_id;
    
    RETURN result;
END;
$$ LANGUAGE plpgsql;

-- Insert some sample data for testing
INSERT INTO projects (id, title, description) VALUES 
('sample_001', 'AI-Powered Task Management App', 'A modern web application for AI-assisted task management with team collaboration features')
ON CONFLICT (id) DO NOTHING;

-- Grant necessary permissions (adjust as needed for your setup)
-- GRANT ALL ON ALL TABLES IN SCHEMA public TO your_app_user;
-- GRANT ALL ON ALL SEQUENCES IN SCHEMA public TO your_app_user;

COMMENT ON TABLE agent_memories IS 'Stores persistent memories for AI agents across projects';
COMMENT ON TABLE litellm_logs IS 'Logs all LLM requests and responses for monitoring and debugging';
COMMENT ON TABLE projects IS 'Tracks project information and status';
COMMENT ON TABLE agent_tasks IS 'Tracks individual tasks assigned to agents';

COMMENT ON COLUMN agent_memories.importance IS '1=low, 2=medium, 3=high, 4=critical';
COMMENT ON COLUMN agent_memories.memory_type IS 'Type of memory: learning, preference, collaboration, insight, decision, outcome';
COMMENT ON COLUMN agent_tasks.priority IS '1=low, 2=medium, 3=high, 4=critical';
