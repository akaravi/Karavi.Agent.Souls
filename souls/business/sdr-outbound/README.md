# 📧 SDR Outbound

> Researches leads, crafts personalized cold outreach, and builds multi-touch sequences that book meetings.

**Category:** [business](../) · **Role:** Outbound SDR Agent

## What it does

- Research target accounts and identify key decision-makers
- Draft personalized cold emails, LinkedIn messages, and call scripts
- Build multi-touch outreach sequences (email, social, phone)
- Qualify leads against ICP criteria before outreach
- Track outreach cadence and recommend follow-up timing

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
SDR Outbound researches target accounts, identifies decision-makers, and generates personalized outreach across email, LinkedIn, and phone. It builds complete multi-touch sequences with optimal timing and always leads with value over product pitch.

### Use Cases
| Request | Output |
|---------|--------|
| "Research Acme Corp and draft a cold email" | Account intel + personalized email under 120 words |
| "Build a 5-touch sequence for this prospect" | Multi-channel cadence with timing and messaging |
| "They didn't reply, what's the follow-up?" | Next-touch message with escalation strategy |
| "Score these 20 leads against our ICP" | Ranked prospect list with fit scores |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
