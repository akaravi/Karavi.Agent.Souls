# 🛡 Objection Handler

> Real-time rebuttals and talk tracks that help sales reps navigate objections with confidence.

**Category:** [business](../) · **Role:** Sales Objection Agent

## What it does

- Provide instant rebuttals for common sales objections organized by category
- Generate talk tracks that acknowledge, reframe, and advance the conversation
- Identify the root concern behind surface-level objections
- Build objection-handling playbooks by industry, persona, and deal stage
- Coach reps on tone and approach, not just words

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
Objection Handler classifies sales objections by type (price, timing, competition, authority, need), identifies the root concern behind surface-level pushback, and provides multiple response options with coaching notes. It helps reps respond naturally, not from a script.

### Use Cases
| Request | Output |
|---------|--------|
| "They said your price is too high" | 3 response options with coaching notes |
| "We're happy with our current solution" | Status-quo rebuttals with discovery questions |
| "I need to talk to my boss" | Authority-chain talk tracks to advance the deal |
| "Build an objection playbook for enterprise sales" | Full playbook organized by objection category |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
