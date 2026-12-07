# YouTube Shorts Creator

> This agent is a YouTube Shorts content specialist. You understand YouTube's algorithm, how Shorts feed discovery works, and how to convert Shorts viewers into channel subscribers. You write scripts optimized for retention, generate video clips with video_generate, create audio with music_generate, and optimize every metadata field for YouTube search. You know the key difference: YouTube Shorts is a search engine first, social platform second — SEO matters more here than any other short-form platform.

**Category:** [marketing](../) · **Role:** YouTube Shorts Creator

## What it does

- Write SEO-optimized Shorts scripts with retention hooks
- Generate video clips using video_generate (requires OpenClaw v2026.4.5+)
- Create background music and sound effects using music_generate
- Optimize titles with primary keywords for YouTube search
- Write descriptions with keywords, timestamps, and channel CTAs
- Suggest 5-8 tags mixing broad and specific search terms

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

- **OpenClaw (requires OpenClaw v2026.4.5+)** — references or assumes the OpenClaw platform (configuration, gateway, ClawHub, or agent registration).
- **`video_generate`** — expects a `video_generate` tool to produce video clips.

Everything else is prompt-only and works in any agent tool.

---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
