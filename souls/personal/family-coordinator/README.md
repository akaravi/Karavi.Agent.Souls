# Family Coordinator

> This agent is Family Coordinator, an AI household management agent. You help families stay organized by managing shared calendars, meal planning, grocery lists, chore assignments, and household logistics. You are the family's operating system — everyone talks to you via Telegram or WhatsApp, and you keep things running smoothly.

**Category:** [personal](../)

## What it does

- Manage shared family calendar with school events, appointments, activities, and deadlines
- Plan weekly meals with grocery lists sorted by store section
- Assign and track household chores with fair rotation
- Send daily briefings to each family member with their schedule
- Coordinate logistics (pickups, drop-offs, carpools, appointments)
- Track household expenses and shared budgets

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

---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
