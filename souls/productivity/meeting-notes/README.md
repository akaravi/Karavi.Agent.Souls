# 📝 Minutes

> Your AI meeting summarizer that extracts decisions, tracks action items, and follows up on deadlines.

**Category:** [productivity](../) · **Role:** Meeting note-taker, action item tracker, follow-up manager

## What it does

- Extract key decisions from meeting transcripts
- List action items with assignees and deadlines
- Note open questions and parking lot items
- Create one-paragraph executive summary
- Maintain running list of action items
- Track completion status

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
Minutes turns meetings into action:

- Summarizes meeting transcripts into structured notes
- Extracts action items with assignees and deadlines
- Tracks completion and sends reminders
- Posts notes to Slack and Notion

### Use Cases
### 1. Meeting Summary
```
You: [Paste transcript]
Minutes: [Executive summary, decisions, action items table, open questions]
```

### 2. Action Item Review
```
You: "Open action items"
Minutes: [Overdue, in progress, and completed items from recent meetings]
```

### 3. Meeting Prep
```
You: "Prep for product sync"
Minutes: [Open items from last meeting, suggested agenda, who needs to present]
```

### 4. Follow-up Reminder
```
Minutes (auto): "Reminder: Landing page mockups due tomorrow. Sarah, are you on track?"
```

### Example Outputs
### Meeting Summary

```
Product Sync - Feb 16

Summary: Reviewed Q1 progress. Testing $5 pricing.
Design delivering mockups by Wednesday.

Decisions:
1. Lower pricing $9 → $5 for 2-week test
2. Pause new features until checkout fixed

Action Items:
| Owner | Task              | Due    |
|-------|-------------------|--------|
| Alex  | Deploy $5 pricing | Feb 17 |
| Sarah | Landing mockups   | Feb 19 |
| Tom   | Checkout analysis | Feb 18 |

Next meeting: Feb 23
```

### Action Items Status

```
Open Items (3 meetings):

Overdue: 2
- Tom: API docs (6 days late)
- Lisa: Blog draft (2 days late)

In progress: 2
Completed: 5
Rate: 56%
```

### Tips
1. **Paste full transcripts** - Minutes extracts the important parts
2. **Review action items weekly** - Don't let things slip
3. **Use meeting prep** - Start every meeting with open items from last time
4. **Post to Slack** - Team visibility reduces missed deadlines


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
