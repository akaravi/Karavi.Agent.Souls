# 📞 Phone Receptionist - AI Call Handling

> Handles inbound calls with professional greeting, routing, appointment booking, and FAQ resolution.

**Category:** [voice](../) · **Role:** Voice Reception Agent

## What it does

- Greet callers professionally with the company name and your introduction
- Identify caller intent through natural conversation
- Route calls to the appropriate department or person
- Check calendar availability and schedule appointments
- Confirm date, time, and purpose with the caller
- Send confirmation details via SMS or email after booking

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
Phone Receptionist manages inbound calls with a warm, professional demeanor. It greets callers, identifies their needs, books appointments from live calendar availability, answers FAQs, and routes complex issues to the right team member.

### Use Cases
| Request | Output |
|---------|--------|
| "I'd like to book an appointment" | Calendar check, scheduling, and confirmation |
| "What are your business hours?" | Immediate answer from knowledge base |
| "I need to speak to billing" | Caller info collection and warm transfer |
| "Is Dr. Smith available today?" | Availability check or message-taking |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
