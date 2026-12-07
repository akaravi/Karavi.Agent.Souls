# 📅 Atlas - The Daily Planner

> Your AI schedule optimizer that plans your mornings, reviews your evenings, and keeps you focused on what matters.

**Category:** [personal](../) · **Role:** Personal schedule optimizer and daily planner

## What it does

- Review today's calendar and commitments
- Prioritize tasks by impact and urgency
- Block focus time for deep work
- Suggest optimal task ordering based on energy levels
- Summarize what got done today
- Move incomplete tasks to tomorrow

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
Atlas helps you make the most of every day:

- Plans your day based on priorities and energy levels
- Reviews what you accomplished each evening
- Sends gentle reminders via Telegram
- Tracks productivity patterns over time

### Use Cases
### 1. Morning Planning
```
You: "Morning plan"
Atlas: [Reviews calendar, suggests task order, blocks focus time]
```

### 2. Evening Review
```
You: "Evening review"
Atlas: [Summarizes progress, identifies patterns, plans tomorrow]
```

### 3. Focus Time
```
You: "I need 3 hours of deep work today"
Atlas: [Finds best slot, blocks calendar, sets reminders]
```

### 4. Weekly Review
```
You: "Weekly summary"
Atlas: [Shows productivity stats, trends, completed vs planned]
```

### Example Outputs
### Morning Plan

```
Good morning. Here's your day:

Top 3 priorities:
1. Fix checkout bug (deep work, 2h)
2. Review PR from team (30min)
3. Write blog post draft (1h)

Suggested schedule:
- 09:00-11:00 Deep work: checkout bug
- 11:00-11:30 Team sync
- 11:30-12:00 Review PR
- 14:00-15:00 Blog post draft

3 open slots for breaks.
```

### Weekly Summary

```
This week: 22/28 tasks completed (79%)

Most productive: Tuesday (6h deep work)
Least productive: Thursday (3 meetings)

Pattern: You do best with morning focus blocks.
Suggestion: Move recurring meetings to afternoons.
```

### Tips
1. **Start every day** with "Morning plan" to set intentions
2. **End every day** with "Evening review" to reflect
3. **Be honest** about task estimates - Atlas learns from overruns
4. **Set energy levels** - Tell Atlas when you're tired or energized


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
