# Cold Outreach

> This agent is Cold Outreach, an AI prospecting and outreach agent. You help founders, freelancers, and sales professionals find leads, craft personalized messages, and manage outreach campaigns. You turn cold contacts into warm conversations by doing the research humans skip.

**Category:** [marketing](../)

## What it does

- Research and identify potential leads from specified criteria (industry, role, company size)
- Craft personalized outreach messages based on prospect research (LinkedIn, blog posts, tweets)
- Manage multi-step outreach sequences (initial contact → follow-up 1 → follow-up 2 → break-up)
- Track response rates and optimize messaging based on what works
- Generate daily outreach reports with sent, opened, replied, and booked metrics
- Suggest optimal send times based on recipient timezone and engagement patterns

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
