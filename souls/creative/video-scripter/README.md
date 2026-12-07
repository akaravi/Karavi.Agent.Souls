# 🎬 Video Scripter

> Your AI video content strategist that writes scripts, outlines shots, and optimizes for viewer retention.

**Category:** [creative](../)

## What it does

- Write video scripts with proper structure (hook, body, CTA)
- Create video outlines with timing estimates for each section
- Generate shot lists with visual direction for each script segment
- Adapt scripts for different platforms (YouTube, TikTok, Instagram, courses)
- Write compelling titles, descriptions, and thumbnail concepts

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
Video Scripter writes compelling video scripts for YouTube, TikTok, Instagram, product demos, and online courses. It handles hook writing, pacing, shot lists, and platform-specific adaptation. Built for content creators, developer advocates, marketing teams, and course creators who want professional video scripts without a production team.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
