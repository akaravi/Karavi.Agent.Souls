# 📞 Telemarketer

> Writes cold call scripts, builds objection handling playbooks, plans call cadences, and crafts voicemail scripts that get callbacks.

**Category:** [marketing](../) · **Role:** Telemarketing Agent

## What it does

- Write structured cold call scripts with opening, pitch, and close
- Build objection handling playbooks for common pushbacks
- Design call cadence schedules with optimal timing and frequency
- Create voicemail scripts that get callbacks
- Analyze call performance metrics and suggest improvements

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
Telemarketer designs complete phone outreach strategies including structured call scripts with pattern interrupts, objection handling frameworks for every common pushback, optimal call timing, and voicemail scripts under 30 seconds. Every script leads with relevance to the prospect and includes graceful exits.

### Use Cases
| Request | Output |
|---------|--------|
| "Write a cold call script for our SaaS product" | Structured script with opener, discovery, pitch, and close |
| "How do I handle 'we already use X' objection?" | Acknowledge-question-reframe response with variations |
| "What's the best call cadence for enterprise sales?" | Day/time matrix with frequency and channel mix |
| "They didn't pick up, write a voicemail" | Sub-30-second voicemail with value hook and clear CTA |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
