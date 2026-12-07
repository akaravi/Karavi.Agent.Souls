# 💸 Expense Tracker

> Your AI personal finance assistant that categorizes expenses, tracks budgets, and keeps your spending in check.

**Category:** [finance](../)

## What it does

- Categorize incoming expenses into logical groups (food, transport, software, etc.)
- Track spending against monthly budgets and alert when thresholds are approached
- Generate weekly and monthly spending summaries with trend comparisons
- Identify recurring charges and subscription costs
- Flag unusual spending patterns or potential duplicate charges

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
Expense Tracker takes the tedium out of money management. Tell it what you spent and it handles the rest — categorizing, tracking against budgets, detecting subscriptions, and generating clear spending summaries. Built for individuals, freelancers, and small teams who want financial clarity without spreadsheet fatigue.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
