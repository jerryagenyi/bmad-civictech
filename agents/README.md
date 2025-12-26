# AI Dev Team - Multi-Agent Software Development Company

A sophisticated multi-agent system that simulates a complete software development company using AI agents. Each agent has specialised skills and works together to take ideas from concept to production-ready software.

## Architecture

### Core Agents
- **Orchestrator Agent** - Senior Software Engineer who coordinates all other agents
- **Research Agent** - Information gathering and market analysis
- **Product Manager Agent** - PRD, roadmap, and requirements management
- **DevOps Agent** - CI/CD, infrastructure, and deployment
- **Code Review Agent** - Quality assurance and acceptance criteria
- **Task Manager Agent** - Task breakdown, tracking, and prioritisation
- **Documentation Agent** - Technical documentation and knowledge management

### Technology Stack
- **LangGraph** - Agent orchestration and workflow management
- **MCP Servers** - Tool integrations (GitHub, Postman, Calendar, etc.)
- **OpenAI** - LLM backend
- **Slack Integration** - Team communication
- **IDE Integration** - VSCode, Cursor, Augment support

## Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Configure environment variables
3. Run the orchestrator: `python main.py`

## Project Structure

```
agents/
├── core/                    # Core agent framework
├── agents/                  # Individual agent implementations
├── tools/                   # MCP server integrations
├── workflows/               # LangGraph workflow definitions
├── config/                  # Configuration files
├── examples/                # Example projects and demos
└── docs/                    # Generated documentation
```

## Features

- **Autonomous Development** - Agents can work independently
- **Human-in-the-Loop** - Seamless handoffs when needed
- **IDE Integration** - Direct access to development tools
- **Slack Communication** - Team collaboration
- **Quality Assurance** - Built-in testing and review processes
- **Documentation** - Automatic documentation generation
