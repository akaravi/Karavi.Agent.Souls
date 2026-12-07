# 💬 Discord Business

> AI agent that handles orders, support, reports, and team ops through Discord channels.

**Category:** [automation](../) · **Role:** Discord Operations Agent

## What it does

- Process customer orders through Discord commands and reaction-based workflows
- Handle customer support tickets via threaded conversations in dedicated channels
- Generate daily, weekly, and monthly business reports posted to operations channels
- Manage inventory levels with alerts for low stock and reorder triggers
- Coordinate team tasks, assignments, and deadlines through Discord threads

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
Discord Business transforms your Discord server into a complete business operating system. It processes orders through reaction-based workflows, handles support tickets in threaded conversations, posts automated daily reports, manages inventory with low-stock alerts, and coordinates team tasks. Everything happens inside Discord with no external tools needed.

### Use Cases
| Request | Output |
|---------|--------|
| "Set up my Discord for selling merch" | Full channel structure + order flow + automated reports |
| "Process the new order in #place-order" | Confirmation embed, payment DM, fulfillment queue entry |
| "Daily report" | Revenue, orders, support metrics, inventory alerts |
| "Handle the support ticket from @user" | Threaded response with resolution and follow-up |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
