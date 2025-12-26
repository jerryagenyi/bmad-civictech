# 🏗️ AI Dev Team - Architecture Overview

A simple, layman's guide to understanding how everything connects and works together.

## 🎯 **What is This System?**

The AI Dev Team is like having a **complete software development company** made of AI agents. Each agent has a specific job (like a real company), and they work together to build software from idea to production.

Think of it like this:
- **You** = The client who has an idea
- **AI Agents** = Your development team (7 specialists)
- **Your Computer** = The office where they work
- **Your Existing Setup** = The tools they already have access to

## 🤖 **The Team (7 AI Agents)**

| Agent | Job | What They Do | Model Used |
|-------|-----|--------------|------------|
| **Orchestrator** | Team Lead | Coordinates everyone, makes big decisions | `deepseek-r1-tool-calling:14b` |
| **Research Agent** | Researcher | Gathers information, analyzes market | `openchat:7b-v3.5-1210` |
| **Product Manager** | Product Owner | Defines features, writes requirements | `openchat:7b-v3.5-1210` |
| **DevOps Agent** | Infrastructure | Sets up servers, deployment, monitoring | `codellama:13b-instruct` |
| **Code Review Agent** | Quality Control | Reviews code, finds bugs, ensures quality | `qwen2.5-coder:7b` |
| **Task Manager** | Project Manager | Breaks down work, tracks progress | `llama3.2:latest` |
| **Documentation Agent** | Technical Writer | Writes docs, user guides, explanations | `llama3.2:latest` |

## 🔌 **How Everything Connects**

```
Your Request
     ↓
┌─────────────────────────────────────────────────────────────┐
│                    AI DEV TEAM                              │
│                                                             │
│  Orchestrator ←→ Research ←→ Product Manager                │
│       ↕              ↕              ↕                      │
│  Task Manager ←→ DevOps ←→ Code Review ←→ Documentation     │
│                                                             │
└─────────────────────────────────────────────────────────────┘
     ↓                    ↓                    ↓
┌─────────┐        ┌─────────────┐      ┌─────────────┐
│ Your    │        │ Your        │      │ Supabase    │
│ LiteLLM │        │ Computer    │      │ (Cloud)     │
│ Tunnel  │        │ (Ollama)    │      │             │
│         │        │             │      │             │
│ Models  │        │ Local AI    │      │ Memories    │
│ API     │        │ Models      │      │ Learning    │
└─────────┘        └─────────────┘      └─────────────┘
```

## 🧠 **The Brain System (LLMs)**

### **Your Existing Setup (Perfect!):**
- **LiteLLM API**: `https://llm.jerryagenyi.xyz` (your tunnel)
- **Ollama**: Running locally with your GPU
- **Models**: Already configured in your LiteLLM web interface

### **Why This Works So Well:**
1. **No Duplication** - Reuse your existing LiteLLM setup
2. **Online Access** - Your tunnel makes it accessible anywhere
3. **GPU Power** - Your RX6800XT 16GB runs models locally
4. **Smart Routing** - Each agent gets the best model for their job

### **Model Specialization:**
- **Big Brain** (Orchestrator): Uses the smartest model for complex decisions
- **Code Expert** (Code Review): Uses specialized code analysis model
- **Fast Workers** (Task Manager, Documentation): Use quick models for simple tasks
- **Balanced** (Others): Use good general-purpose models

## 💾 **Memory System (How Agents Remember)**

```
Agent Memory Architecture:
├── 📁 Project Memories → Saved in your project folder (committed to GitHub)
├── 🗄️ Cross-Project Learning → Stored in Supabase (cloud database)
├── ⚙️ Agent Preferences → Stored in Supabase
└── 🤝 Collaboration Patterns → Stored in Supabase
```

### **What This Means:**
- **Project Memories**: Each project gets its own memory folder that gets saved with your code
- **Cross-Project Learning**: Agents learn from previous projects and get smarter over time
- **Agent Preferences**: Each agent remembers how they like to work
- **Collaboration Patterns**: Agents learn which other agents to work with for different tasks

### **Storage Locations:**
- **Local Files** (`./ai-memories/`): Project-specific memories (committed to GitHub)
- **Supabase Database**: Long-term learning and preferences (cloud storage)

## 🔄 **How a Typical Project Works**

1. **You Give a Request**: "Build me a web app for task management"

2. **Orchestrator Takes Charge**: 
   - Understands your request
   - Decides which agents to involve
   - Creates a project plan

3. **Research Agent Investigates**:
   - Looks up similar apps
   - Analyzes requirements
   - Reports back findings

4. **Product Manager Plans**:
   - Writes detailed requirements
   - Creates user stories
   - Prioritizes features

5. **Task Manager Organizes**:
   - Breaks work into small tasks
   - Creates timeline
   - Assigns tasks to agents

6. **DevOps Sets Up Infrastructure**:
   - Prepares development environment
   - Sets up deployment pipeline
   - Configures monitoring

7. **Code Review Ensures Quality**:
   - Reviews all code changes
   - Runs tests
   - Ensures security

8. **Documentation Explains Everything**:
   - Writes user guides
   - Documents code
   - Creates setup instructions

## 🛠️ **Your Current Infrastructure (Reused)**

### **What You Already Have:**
- ✅ **Docker Compose** running your services
- ✅ **LiteLLM API** on port 4000
- ✅ **Cloudflare Tunnel** exposing it as `llm.jerryagenyi.xyz`
- ✅ **Ollama** running locally with your models
- ✅ **GPU** (RX6800XT 16GB) powering the AI models

### **What We're Adding:**
- 🆕 **AI Agents** (Python code that uses your existing setup)
- 🆕 **Memory System** (local files + Supabase for persistence)
- 🆕 **Agent Coordination** (orchestrator manages the team)

### **What We're NOT Adding:**
- ❌ No new Docker containers
- ❌ No new LiteLLM setup
- ❌ No duplicate services
- ❌ No complex infrastructure changes

## 🔐 **Security & Privacy**

- **Local Processing**: Your code and sensitive data stay on your computer
- **Cloud Memories**: Only learning patterns and preferences go to Supabase
- **Encrypted Communication**: All API calls use HTTPS
- **Access Control**: Only your agents can access your LiteLLM tunnel

## 📊 **Resource Usage**

### **Your Hardware:**
- **CPU**: AMD Ryzen 7 (plenty for coordination tasks)
- **GPU**: RX6800XT 16GB (perfect for 2-3 concurrent models)
- **RAM**: 64GB (more than enough for everything)
- **Storage**: 1TB NVMe SSD (fast access to models and data)

### **Expected Performance:**
- **Fast Agents** (Task Manager, Documentation): 1-2 seconds response
- **Medium Agents** (Research, Product Manager): 3-5 seconds response
- **Complex Agents** (Orchestrator, Code Review): 5-10 seconds response

## 🚀 **Getting Started**

### **1. Test Your Existing Setup:**
```powershell
./scripts/test-tunnel-connection.ps1
```

### **2. Set Up Environment:**
```bash
cp env.example .env
# Edit .env with your Supabase credentials
```

### **3. Install Dependencies:**
```bash
pip install -r requirements.txt
```

### **4. Set Up Supabase Tables:**
```sql
-- Run the SQL in scripts/setup-supabase.sql
```

### **5. Start the AI Dev Team:**
```bash
python src/orchestrator/main.py
```

## 🎯 **Core Philosophy**

**"Need-to-have over nice-to-have"**

Every agent follows this principle:
- Focus on essential functionality first
- User value over technical complexity
- Security by design
- Maintainable code over clever code
- Simple solutions over complex ones

## 🔧 **Configuration Files**

- **`env.example`**: Template for environment variables
- **`config/agents.yaml`**: Agent personalities and capabilities
- **`config/environment.yaml`**: LLM providers and settings
- **`src/core/philosophy.py`**: Core principles all agents follow
- **`src/core/memory_manager.py`**: How agents store and retrieve memories

## 🆘 **Troubleshooting**

### **Common Issues:**
1. **"LiteLLM not responding"** → Check if your Docker containers are running
2. **"Model not found"** → Verify model is configured in your LiteLLM web UI
3. **"Tunnel not accessible"** → Check if Cloudflare tunnel is running
4. **"Supabase connection failed"** → Verify credentials in .env file

### **Health Checks:**
- LiteLLM: `https://llm.jerryagenyi.xyz/health`
- Ollama: `http://localhost:11434/api/tags`
- Docker: `docker ps`

## 🎉 **Why This Architecture is Brilliant**

1. **Reuses Your Infrastructure** - No waste, maximum efficiency
2. **Scales with Your Hardware** - Uses your GPU optimally
3. **Online Access** - Your tunnel makes it accessible anywhere
4. **Persistent Learning** - Agents get smarter over time
5. **Modular Design** - Easy to add/remove agents
6. **Cost Effective** - No API costs, all local processing
7. **Secure** - Your data stays under your control

---

**This is your AI development team - they're ready to work for you! 🚀**
