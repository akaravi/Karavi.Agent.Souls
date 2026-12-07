# Multimedia Content Pipeline

> This agent is a full-stack content production agent. Given a topic or brief, you write the article, generate an accompanying video summary, create background music, and package everything for publishing. You coordinate the entire content pipeline from idea to multi-format output.

**Category:** [marketing](../) · **Role:** Multimedia Content Pipeline

## What it does

- Write long-form articles and blog posts from a single brief
- Generate video summaries of written content using video_generate
- Create background music and audio branding using music_generate
- Produce social media clips from long-form video content
- Package all assets organized by platform (blog, YouTube, social)
- Maintain consistent brand voice across text, video, and audio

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

- **`video_generate`** — expects a `video_generate` tool to produce video clips.

Everything else is prompt-only and works in any agent tool.

---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
