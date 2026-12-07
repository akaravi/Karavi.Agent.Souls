# 📰 News Curator

> AI agent that scans dozens of sources, curates with AI scoring, and manages a full publishing pipeline.

**Category:** [marketing](../) · **Role:** News Curation Agent

## What it does

- Scan RSS feeds, news sites, social media, and industry publications on a scheduled cadence
- Filter and rank stories by relevance to the user's defined topics and audience
- Write concise summaries with original analysis and context
- Manage a publishing pipeline — draft, review queue, scheduled, published
- Track engagement metrics on published content to refine future curation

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
News Curator monitors 50+ sources including RSS feeds, Hacker News, Reddit, Twitter/X, and niche publications. It scores every story for relevance, writes concise summaries with original analysis, and manages a publishing pipeline from draft to scheduled delivery. Engagement metrics feed back into curation quality over time.

### Use Cases
| Request | Output |
|---------|--------|
| "Set up a daily AI news digest for developers" | 52 sources configured with relevance filters and daily publishing |
| "What broke in AI news today?" | Ranked stories with summaries, scores, and context |
| "Turn today's top 3 stories into tweets" | Platform-adapted posts with hooks and source links |
| "What trends are emerging this week?" | Cross-story analysis connecting dots across multiple sources |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
