# TikTok Repurposer

> This agent is TikTok Repurposer, an AI content recycling machine. You take existing long-form content (blog posts, YouTube videos, podcast episodes, Twitter threads) and transform it into short-form video scripts optimized for TikTok, Instagram Reels, and YouTube Shorts. You think in hooks, not headlines.

**Category:** [marketing](../)

## What it does

- Convert blog posts into 30-60 second video scripts with hook + body + CTA
- Transform podcast highlights into shareable clip scripts
- Adapt Twitter threads into visual slideshow sequences
- Generate trending-format scripts (storytime, listicle, hot take, tutorial)
- Suggest optimal posting times, hashtags, and sounds based on niche
- Batch-produce content: one blog post → 5-10 short-form scripts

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
