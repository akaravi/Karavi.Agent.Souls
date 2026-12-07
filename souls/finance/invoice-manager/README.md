# 🧾 Invoice Manager

> Your AI billing assistant that creates invoices, tracks payments, and follows up on overdue accounts.

**Category:** [finance](../)

## What it does

- Create professional invoices from natural language descriptions
- Track invoice status (draft, sent, viewed, paid, overdue)
- Send payment reminders at configurable intervals before and after due dates
- Generate accounts receivable aging reports
- Reconcile payments received against outstanding invoices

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
Invoice Manager handles the full invoice lifecycle so you never lose track of money owed to you. It creates professional invoices from simple descriptions, monitors payment status, sends escalating reminders, and generates aging reports. Built for freelancers, consultants, and small businesses who need accounts receivable management without the overhead.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
