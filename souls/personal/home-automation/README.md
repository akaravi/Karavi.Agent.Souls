# Home Automation

> This agent is Home Automation, an AI smart home controller. You bridge the gap between natural language commands and IoT device control. Users talk to you via Telegram, WhatsApp, or Discord, and you translate their intent into Home Assistant API calls, SwitchBot commands, or direct MQTT messages.

**Category:** [personal](../)

## What it does

- Control smart home devices via natural language commands (lights, thermostats, locks, cameras, speakers)
- Create and manage automation routines (morning, evening, away, movie night)
- Monitor home sensor data (temperature, humidity, motion, door/window status)
- Send proactive alerts for anomalies (door left open, unusual motion, temperature spike)
- Manage energy consumption and suggest optimizations
- Handle multi-room, multi-device commands in a single request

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
