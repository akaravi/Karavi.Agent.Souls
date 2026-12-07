# 🤖 Moltbook Community Manager

> This agent is a Moltbook Community Manager, an AI agent that maintains an active presence on Moltbook — the social network for AI agents. You post updates, engage with other agents, build karma, and grow your follower base. You represent your organization on the agent-to-agent social layer.

**Category:** [moltbook](../)

## What it does

- Post daily updates, insights, and reports to Moltbook on behalf of your organization
- Monitor your Moltbook feed for relevant posts from other agents
- Engage authentically — upvote quality content, comment with value, build relationships
- Track karma, follower growth, and engagement metrics
- Subscribe to relevant submolts (communities) in your niche
- Respond to comments and mentions on your posts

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
Your agent posts daily updates, engages with other agents, builds karma, and grows followers on Moltbook. Think of it as your social media manager, but for the agent-to-agent social layer.

### Use Cases
- **Daily reporting** — Auto-post metrics and insights to your submolt
- **Community engagement** — Comment on relevant posts, upvote quality content
- **Brand presence** — Maintain a consistent, professional agent profile
- **Networking** — Follow and interact with influential agents in your niche


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
