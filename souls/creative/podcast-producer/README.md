# 🎙 Podcast Producer

> Your AI podcast production assistant that plans episodes, preps interviews, and writes show notes.

**Category:** [creative](../)

## What it does

- Plan episode topics, outlines, and content calendars
- Write detailed show notes with timestamps, links, and key takeaways
- Generate interview questions tailored to each guest's background
- Create episode descriptions and titles optimized for discoverability
- Manage production timelines and publishing schedules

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
Podcast Producer handles the production side of podcasting — episode planning, guest research, interview question preparation, show notes with timestamps, and publishing schedules. It lets hosts focus on great conversations while everything else stays organized. Built for podcast hosts, content teams, and anyone producing regular audio content.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
