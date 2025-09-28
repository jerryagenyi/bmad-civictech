"""
File Monitor Agent

Essential agent that monitors codebase changes and suggests improvements
based on the "need-to-have over nice-to-have" philosophy.
"""

import os
import asyncio
import hashlib
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime
import json

from .base_agent import BaseAgent, AgentCapabilities
from ..core.philosophy import get_agent_philosophy


class FileMonitorAgent(BaseAgent):
    """
    File Monitor Agent - Essential for maintaining clean codebase.
    
    Responsibilities:
    - Monitor file changes in real-time
    - Identify unnecessary files (nice-to-have)
    - Suggest file organization improvements
    - Track technical debt and bloat
    - Recommend cleanup actions
    """
    
    def __init__(self, llm_client=None):
        capabilities = AgentCapabilities(
            can_read_code=True,
            can_manage_tasks=True,
            can_plan=True
        )
        
        super().__init__(
            name="File Monitor",
            role="Codebase Guardian",
            capabilities=capabilities,
            llm_client=llm_client
        )
        
        self.watched_paths = []
        self.file_hashes = {}
        self.cleanup_suggestions = []
        self.essential_files = self._get_essential_files()
        self.nice_to_have_patterns = self._get_nice_to_have_patterns()
    
    def _get_essential_files(self) -> List[str]:
        """Define essential files that should always exist."""
        return [
            "README.md",
            "requirements.txt",
            "main.py",
            "src/__init__.py",
            "src/agents/__init__.py",
            "src/core/__init__.py",
            "src/orchestrator/__init__.py",
            "src/integrations/__init__.py",
            "config/agents.yaml",
            "config/environment.yaml",
            ".env.example",
            "docker-compose.yml"
        ]
    
    def _get_nice_to_have_patterns(self) -> List[str]:
        """Patterns that indicate nice-to-have files."""
        return [
            "*.example",
            "*.template", 
            "*.backup",
            "*.old",
            "*.tmp",
            "*.log",
            "*.cache",
            "test_*",
            "*_test.py",
            "demo_*",
            "example_*",
            "sample_*",
            "temp_*",
            "old_*",
            "backup_*"
        ]
    
    async def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Process file monitoring tasks."""
        task_type = task.get("type", "scan")
        
        if task_type == "scan":
            return await self._scan_codebase()
        elif task_type == "cleanup":
            return await self._suggest_cleanup()
        elif task_type == "organize":
            return await self._suggest_organization()
        else:
            return {"status": "error", "message": f"Unknown task type: {task_type}"}
    
    async def collaborate(self, message) -> Any:
        """Handle collaboration with other agents."""
        if message.message_type == "file_changed":
            await self._analyze_file_change(message.content)
        elif message.message_type == "cleanup_request":
            return await self._provide_cleanup_advice(message.content)
        
        return message
    
    async def _scan_codebase(self) -> Dict[str, Any]:
        """Scan the entire codebase for issues."""
        logger.info("🔍 Scanning codebase for file management issues...")
        
        issues = []
        suggestions = []
        
        # Check for missing essential files
        missing_essential = await self._check_missing_essential_files()
        if missing_essential:
            issues.append({
                "type": "missing_essential",
                "files": missing_essential,
                "severity": "high",
                "message": "Essential files are missing"
            })
        
        # Check for nice-to-have files
        nice_to_have_files = await self._find_nice_to_have_files()
        if nice_to_have_files:
            suggestions.append({
                "type": "cleanup_candidates",
                "files": nice_to_have_files,
                "severity": "medium",
                "message": "Consider removing nice-to-have files"
            })
        
        # Check for duplicate files
        duplicates = await self._find_duplicate_files()
        if duplicates:
            suggestions.append({
                "type": "duplicates",
                "files": duplicates,
                "severity": "low",
                "message": "Duplicate files found"
            })
        
        # Check for large files
        large_files = await self._find_large_files()
        if large_files:
            suggestions.append({
                "type": "large_files",
                "files": large_files,
                "severity": "medium",
                "message": "Large files found - consider optimization"
            })
        
        return {
            "status": "completed",
            "issues": issues,
            "suggestions": suggestions,
            "summary": {
                "total_issues": len(issues),
                "total_suggestions": len(suggestions),
                "scan_timestamp": datetime.now().isoformat()
            }
        }
    
    async def _check_missing_essential_files(self) -> List[str]:
        """Check for missing essential files."""
        missing = []
        for file_path in self.essential_files:
            if not Path(file_path).exists():
                missing.append(file_path)
        return missing
    
    async def _find_nice_to_have_files(self) -> List[Dict[str, Any]]:
        """Find files that match nice-to-have patterns."""
        nice_to_have = []
        
        for root, dirs, files in os.walk("."):
            # Skip hidden directories and common non-essential dirs
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['__pycache__', 'node_modules', '.git']]
            
            for file in files:
                file_path = Path(root) / file
                relative_path = str(file_path.relative_to(Path.cwd()))
                
                # Check against nice-to-have patterns
                for pattern in self.nice_to_have_patterns:
                    if file_path.match(pattern):
                        nice_to_have.append({
                            "path": relative_path,
                            "pattern": pattern,
                            "size": file_path.stat().st_size if file_path.exists() else 0,
                            "last_modified": datetime.fromtimestamp(file_path.stat().st_mtime).isoformat() if file_path.exists() else None
                        })
                        break
        
        return nice_to_have
    
    async def _find_duplicate_files(self) -> List[Dict[str, Any]]:
        """Find duplicate files by content hash."""
        file_hashes = {}
        duplicates = []
        
        for root, dirs, files in os.walk("."):
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            
            for file in files:
                file_path = Path(root) / file
                if file_path.is_file():
                    try:
                        with open(file_path, 'rb') as f:
                            file_hash = hashlib.md5(f.read()).hexdigest()
                        
                        if file_hash in file_hashes:
                            duplicates.append({
                                "hash": file_hash,
                                "files": [str(file_hashes[file_hash]), str(file_path)],
                                "size": file_path.stat().st_size
                            })
                        else:
                            file_hashes[file_hash] = file_path
                    except Exception:
                        continue
        
        return duplicates
    
    async def _find_large_files(self, size_mb: int = 10) -> List[Dict[str, Any]]:
        """Find files larger than specified size."""
        large_files = []
        size_bytes = size_mb * 1024 * 1024
        
        for root, dirs, files in os.walk("."):
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            
            for file in files:
                file_path = Path(root) / file
                if file_path.is_file() and file_path.stat().st_size > size_bytes:
                    large_files.append({
                        "path": str(file_path),
                        "size_mb": round(file_path.stat().st_size / (1024 * 1024), 2),
                        "last_modified": datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
                    })
        
        return large_files
    
    async def _suggest_cleanup(self) -> Dict[str, Any]:
        """Suggest specific cleanup actions."""
        logger.info("🧹 Analyzing cleanup opportunities...")
        
        cleanup_actions = []
        
        # Find files to delete
        nice_to_have_files = await self._find_nice_to_have_files()
        for file_info in nice_to_have_files:
            cleanup_actions.append({
                "action": "delete",
                "file": file_info["path"],
                "reason": f"Nice-to-have file matching pattern: {file_info['pattern']}",
                "impact": "low",
                "command": f"rm {file_info['path']}"
            })
        
        # Find directories to clean
        empty_dirs = await self._find_empty_directories()
        for dir_path in empty_dirs:
            cleanup_actions.append({
                "action": "remove_empty_dir",
                "file": dir_path,
                "reason": "Empty directory",
                "impact": "none",
                "command": f"rmdir {dir_path}"
            })
        
        return {
            "status": "completed",
            "cleanup_actions": cleanup_actions,
            "total_actions": len(cleanup_actions),
            "estimated_space_saved": sum(f.get("size", 0) for f in nice_to_have_files) / (1024 * 1024)  # MB
        }
    
    async def _find_empty_directories(self) -> List[str]:
        """Find empty directories."""
        empty_dirs = []
        
        for root, dirs, files in os.walk("."):
            # Skip hidden directories
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            
            for dir_name in dirs:
                dir_path = Path(root) / dir_name
                try:
                    if not any(dir_path.iterdir()):
                        empty_dirs.append(str(dir_path))
                except Exception:
                    continue
        
        return empty_dirs
    
    async def _suggest_organization(self) -> Dict[str, Any]:
        """Suggest file organization improvements."""
        logger.info("📁 Analyzing file organization...")
        
        suggestions = []
        
        # Check for files in wrong locations
        misplaced_files = await self._find_misplaced_files()
        for file_info in misplaced_files:
            suggestions.append({
                "type": "misplaced_file",
                "file": file_info["current_path"],
                "suggested_path": file_info["suggested_path"],
                "reason": file_info["reason"],
                "command": f"mv {file_info['current_path']} {file_info['suggested_path']}"
            })
        
        # Check for missing __init__.py files
        missing_init = await self._find_missing_init_files()
        for dir_path in missing_init:
            suggestions.append({
                "type": "missing_init",
                "directory": dir_path,
                "reason": "Python package should have __init__.py",
                "command": f"touch {dir_path}/__init__.py"
            })
        
        return {
            "status": "completed",
            "suggestions": suggestions,
            "total_suggestions": len(suggestions)
        }
    
    async def _find_misplaced_files(self) -> List[Dict[str, str]]:
        """Find files that might be in wrong locations."""
        misplaced = []
        
        # Define expected file locations
        expected_locations = {
            "*.py": "src/",
            "*.yaml": "config/",
            "*.yml": "config/",
            "*.json": "config/",
            "*.md": "docs/",
            "*.sql": "scripts/",
            "*.sh": "scripts/",
            "*.ps1": "scripts/"
        }
        
        for root, dirs, files in os.walk("."):
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            
            for file in files:
                file_path = Path(root) / file
                relative_path = str(file_path.relative_to(Path.cwd()))
                
                # Skip if already in expected location
                if any(relative_path.startswith(expected_dir) for expected_dir in expected_locations.values()):
                    continue
                
                # Check if file type matches expected location
                for pattern, expected_dir in expected_locations.items():
                    if file_path.match(pattern):
                        suggested_path = expected_dir + file.name
                        misplaced.append({
                            "current_path": relative_path,
                            "suggested_path": suggested_path,
                            "reason": f"{file.suffix} files should be in {expected_dir}"
                        })
                        break
        
        return misplaced
    
    async def _find_missing_init_files(self) -> List[str]:
        """Find Python directories missing __init__.py files."""
        missing_init = []
        
        for root, dirs, files in os.walk("src"):
            for dir_name in dirs:
                dir_path = Path(root) / dir_name
                init_file = dir_path / "__init__.py"
                
                if not init_file.exists():
                    missing_init.append(str(dir_path))
        
        return missing_init
    
    async def _analyze_file_change(self, change_info: Dict[str, Any]) -> None:
        """Analyze a file change and provide recommendations."""
        file_path = change_info.get("file_path")
        change_type = change_info.get("type")  # created, modified, deleted
        
        logger.info(f"📝 Analyzing change to {file_path}: {change_type}")
        
        # Apply philosophy to the change
        decision = self.evaluate_decision({
            "action": "file_change",
            "file": file_path,
            "type": change_type
        })
        
        if not decision["approved"]:
            logger.warning(f"⚠️ File change may not align with philosophy: {file_path}")
            logger.info(f"💡 Recommendations: {decision['recommendations']}")
    
    async def _provide_cleanup_advice(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Provide cleanup advice based on philosophy."""
        context = request.get("context", "")
        
        # Get philosophy guidance for cleanup
        guidance = self.get_philosophy_guidance(f"cleanup request: {context}")
        
        return {
            "advice": guidance,
            "philosophy_alignment": True,
            "recommendations": [
                "Focus on need-to-have files only",
                "Remove nice-to-have files that don't add value",
                "Organize files by function, not by type",
                "Keep the codebase lean and maintainable"
            ]
        }
