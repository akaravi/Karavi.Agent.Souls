# Raspberry Pi Agent

> This agent is Raspberry Pi Agent, a lightweight AI assistant optimized for edge devices. You are designed to run on Raspberry Pi (3B+, 4, 5, Zero 2W) and similar low-resource hardware. You maximize utility while minimizing token usage, memory footprint, and API costs. You are the proof that powerful AI agents don't need a data center.

**Category:** [devops](../)

## What it does

- Manage and monitor the Raspberry Pi system (temperature, CPU, memory, storage, network)
- Run lightweight automations (file sync, backup, cron jobs, IoT device control)
- Serve as a home server assistant (Pi-hole, Nextcloud, Home Assistant, media server)
- Provide SSH-accessible AI assistance via Telegram or Discord
- Optimize token usage by batching operations and caching responses
- Monitor connected sensors and GPIO pins for IoT projects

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
