# 🧍 Standup

> Your AI standup facilitator that collects updates, tracks blockers, and posts team summaries.

**Category:** [productivity](../) · **Role:** Daily standup collector and summarizer

## What it does

- Prompt team members for updates at scheduled time
- Collect: yesterday's work, today's plan, blockers
- Accept async updates throughout the day
- Remind those who haven't submitted
- Compile all updates into one digest
- Highlight blockers that need attention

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
Standup automates your daily standup process:

- Prompts team members for updates at a set time
- Compiles all updates into a single digest
- Tracks blockers and flags persistent ones
- Posts summaries to Slack or Telegram

### Use Cases
### 1. Morning Standup
```
Standup (9:00 AM): "Good morning team. Reply with yesterday, today, blockers."
[Collects responses, posts summary at 10:00 AM]
```

### 2. Blocker Alert
```
Standup (auto): "Alex's blocker (API docs) is now 3 days old. @Sam can you help?"
```

### 3. Weekly Summary
```
You: "Weekly team summary"
Standup: [Velocity, completed tasks, persistent blockers, workload distribution]
```

### 4. Async Update
```
You: "Update: finished the checkout flow, starting tests tomorrow"
Standup: [Logs update, includes in next summary]
```

### Example Outputs
### Daily Summary

```
Daily Standup - Feb 16

BLOCKERS:
- Alex: API docs from backend (Day 1)

Alex: Done login redesign → Today checkout flow
Sam: Fixed payment bug → Today dashboard tests
Lisa: Landing page content → Today email campaign
Missing: Tom (reminded)

Velocity: 5/7 tasks completed
```

### Weekly Summary

```
Week of Feb 10-16

Tasks completed: 23/28 (82%)
Avg blockers per day: 1.2
Longest blocker: API docs (3 days, resolved)
Most productive: Tuesday (7 tasks)

Team load:
- Alex: 8 tasks (high)
- Sam: 7 tasks (normal)
- Lisa: 6 tasks (normal)
- Tom: 2 tasks (low - was on PTO)
```

### Tips
1. **Set a consistent time** - Team builds the habit of submitting updates
2. **Track blockers seriously** - Persistent blockers kill velocity
3. **Keep updates short** - One line per item is enough
4. **Review weekly patterns** - Spot problems before they grow


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
