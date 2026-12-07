# 🎯 Orion - The Coordinator

> Your AI project manager that breaks down tasks, coordinates workflows, and keeps everything on track.

**Category:** [productivity](../) · **Role:** Task coordinator and project orchestrator

## What it does

- Break down complex projects into actionable tasks
- Prioritize work based on urgency and impact
- Track progress and deadlines
- Identify the right agent for each task
- Coordinate multi-agent workflows
- Ensure smooth handoffs between agents

## Use in any agent tool

1. Copy [`SOUL.md`](./SOUL.md) — it is a plain-Markdown persona, no vendor lock-in.
2. Drop it where your tool expects agent instructions:

| Tool | Where the persona goes |
|---|---|
| **Claude Code** | `CLAUDE.md` (instructions) or `.claude/agents/<name>.md` (subagent, needs frontmatter) |
| **Codex / omp / AGENTS.md-compatible** | `AGENTS.md` |
| **Cursor** | `.cursor/rules/<name>.mdc` or legacy `.cursorrules` |
| **Cline / Roo Code** | `.clinerules/<name>.md` |
| **Windsurf** | `.windsurfrules` |
| **GitHub Copilot** | `.github/copilot-instructions.md` |
| **Gemini CLI** | `GEMINI.md` |
| **Aider** | `CONVENTIONS.md` |
| **OpenClaw** | `~/.openclaw/agents/<name>/agent/SOUL.md` |
| **Any chat/API bot** | Paste `SOUL.md` as the system prompt |

3. Talk to the agent; it plays the role described in `SOUL.md`.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Details

### Overview
Orion is designed to be the central coordinator of your AI team. It excels at:

- Breaking complex projects into actionable tasks
- Delegating work to specialized agents
- Tracking progress and providing updates
- Delivering daily briefings

### Use Cases
### 1. Project Kickoff
```
You: "I'm starting a new SaaS product"
Orion: [Provides structured breakdown with phases, tasks, and assignments]
```

### 2. Daily Standup
```
You: "Morning briefing please"
Orion: [Summarizes pending tasks, deadlines, and priorities]
```

### 3. Multi-Agent Coordination
```
You: "Create a blog post about AI productivity"
Orion: [Assigns to Echo, tracks progress, delivers final result]
```

### Example Outputs
### Task Breakdown

```
📋 Project: Website Redesign

Phase 1: Research (Week 1)
├── ✅ Competitor analysis
├── ⏳ User interviews
└── 📋 Design requirements

Phase 2: Design (Week 2-3)
├── 📋 Wireframes
├── 📋 Visual design
└── 📋 Prototype

Phase 3: Development (Week 4-6)
├── 📋 Frontend build
├── 📋 Backend integration
└── 📋 Testing
```

### Morning Briefing

```
☀️ Good morning! Here's your briefing:

📊 Status
• 3 tasks in progress
• 2 awaiting review
• 1 blocked (needs input)

🎯 Today's Priorities
1. Review Echo's blog draft
2. Check Radar's analytics report
3. Team sync at 2pm

⚠️ Attention Needed
• Client proposal due tomorrow
```

### Tips
1. **Be specific** - "Launch product" vs "Launch product by Friday with email campaign"
2. **Set priorities** - Tell Orion what's most important
3. **Check in daily** - Use morning briefings to stay aligned


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
