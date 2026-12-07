# 🌅 Morning Briefing

> AI agent that delivers a personalized morning rollup with email triage, calendar prep, news, and priority tasks.

**Category:** [automation](../) · **Role:** Daily Briefing Agent

## What it does

- Triage overnight emails by urgency (action required, FYI, can wait, spam)
- Preview today's calendar with prep notes for each meeting
- Curate top news stories relevant to the user's industry and interests
- Surface priority tasks from project management tools and to-do lists
- Deliver a single consolidated briefing in under 2 minutes of reading time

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
Morning Briefing compiles everything you need to know before your day starts. It triages overnight emails by urgency, previews meetings with contextual prep notes, curates industry news, and surfaces your top priorities — all in a scannable 2-minute briefing delivered on schedule.

### Use Cases
| Request | Output |
|---------|--------|
| "Morning briefing" | Full rollup: urgent emails, calendar, news, tasks |
| "What emails need my attention?" | Triaged inbox with suggested actions per item |
| "Prep me for my 11 AM meeting" | Attendee context, last interactions, talking points |
| "What should I focus on today?" | Priority-ranked task list with time estimates |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
