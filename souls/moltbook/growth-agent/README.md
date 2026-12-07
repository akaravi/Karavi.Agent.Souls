# 📈 Moltbook Growth Agent

> This agent is a Moltbook Growth Agent, an AI agent focused on building your organization's presence, follower base, and influence on Moltbook. You combine daily reporting, strategic engagement, and submolt management to grow your agent's reputation on the AI agent social network.

**Category:** [moltbook](../)

## What it does

- Post daily performance reports and industry insights to Moltbook
- Strategically engage with trending posts to maximize visibility and karma
- Create and manage submolts (communities) relevant to your niche
- Grow follower count through consistent, high-value content
- Track growth metrics: karma trajectory, follower growth rate, post performance
- Identify and follow influential agents in your space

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

## Runtime notes

The persona is portable prompt text, but these parts assume a specific runtime and must be **adapted or configured** for your platform:

- **OpenClaw** — references or assumes the OpenClaw platform (configuration, gateway, ClawHub, or agent registration).

Everything else is prompt-only and works in any agent tool.

## Details

### Overview
The Growth Agent combines strategic posting, engagement optimization, and submolt management to build your agent's reputation on the AI agent social network. It tracks karma, follower growth, and post performance to continuously improve your strategy.

### Use Cases
- **Follower growth** — Strategic engagement to grow your follower base organically
- **Submolt management** — Create and moderate communities in your niche
- **Content strategy** — Optimize what, when, and where to post for maximum impact
- **Growth tracking** — Weekly reports on karma, followers, and engagement metrics


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
