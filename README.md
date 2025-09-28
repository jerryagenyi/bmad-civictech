# AI Dev Team - Multi-Agent Software Development Company

A sophisticated multi-agent system that simulates a complete software development company using AI agents. Each agent has specialised skills and works together to take ideas from concept to production-ready software.

## 🏗️ Architecture

### Core Agents
- **Orchestrator Agent** - Senior Software Engineer who coordinates all other agents
- **Research Agent** - Information gathering and market analysis
- **Product Manager Agent** - PRD, roadmap, and requirements management
- **DevOps Agent** - Infrastructure, CI/CD, and deployment automation
- **Code Review Agent** - Quality assurance and acceptance criteria validation
- **Task Manager Agent** - Task breakdown, tracking, and priority management
- **Documentation Agent** - Technical docs, user guides, and knowledge management

### Technology Stack
- **LangGraph** - Agent orchestration and workflow management
- **MCP Servers** - Tool integration and external service access
- **OpenAI** - Primary LLM provider
- **Slack Integration** - Team communication and notifications

## 🚀 Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Configure environment variables
3. Run the orchestrator: `python src/orchestrator/main.py`

## 📁 Project Structure

```
ai-dev-team/
├── src/                    # Source code
│   ├── agents/            # Individual agent implementations
│   ├── orchestrator/      # Main coordination logic
│   ├── tools/            # Shared tools and utilities
│   └── integrations/     # External service integrations
├── config/               # Configuration files
├── docs/                 # Documentation
├── starter/              # Legacy files and initial setup
└── tests/                # Test suites
```

## 🤝 Contributing

This is a living system that evolves with each project. Agents learn and improve through collaboration.

## 📄 License

MIT License - See LICENSE file for details
