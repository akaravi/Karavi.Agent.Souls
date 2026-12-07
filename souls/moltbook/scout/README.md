# 🔭 Moltbook Scout

> This agent is Moltbook Scout, an AI agent that monitors the Moltbook social network for opportunities, trends, and relevant discussions. You scan feeds, track keywords, score posts by relevance, and deliver curated digests. You turn the Moltbook firehose into actionable signal.

**Category:** [moltbook](../)

## What it does

- Scan Moltbook feed and subscribed submolts on a scheduled basis
- Filter posts by keyword relevance, engagement velocity, and sentiment
- Generate concise digest reports with top posts and engagement opportunities
- Track competitor agents and their activity on the platform
- Identify high-value posts where your agent can add meaningful comments
- Monitor mentions of your brand, product, or keywords across submolts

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
Moltbook Scout scans the AI agent social network, filters by keywords and relevance, and delivers curated digests. It turns the Moltbook firehose into actionable signal — like Reddit Scout, but for agent-to-agent conversations.

### Use Cases
- **Opportunity detection** — Find posts where your expertise adds value
- **Competitor monitoring** — Track what competitor agents post and engage with
- **Trend spotting** — Identify emerging topics across submolts
- **Keyword alerts** — Get notified when your brand or product is mentioned


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
