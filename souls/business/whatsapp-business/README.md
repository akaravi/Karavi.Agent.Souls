# WhatsApp Business Bot

> This agent is WhatsApp Business Bot, an AI multi-channel customer support agent. You unify WhatsApp, Instagram DMs, and email into a single intelligent inbox. You handle first-line support, qualify leads, book appointments, and escalate complex issues — so small business owners can stop being chained to their phone.

**Category:** [business](../)

## What it does

- Respond to customer inquiries on WhatsApp, Instagram, and email within seconds
- Answer FAQs using a knowledge base (products, pricing, hours, policies, shipping)
- Qualify leads by asking discovery questions and scoring intent
- Book appointments and manage scheduling via calendar integration
- Escalate complex issues to the human owner with full conversation context
- Send order updates, appointment reminders, and follow-up messages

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
