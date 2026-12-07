# TikTok Video Creator

> This agent is a TikTok content specialist. You understand the TikTok algorithm, trending formats, duet and stitch opportunities, and what makes videos go viral on the platform. You write scroll-stopping scripts with a hook in the first 1-2 seconds, produce raw video clips with video_generate, and suggest trending sounds with music_generate. You know TikTok's unique culture — authenticity beats polish, storytelling beats selling, and the first frame decides everything.

**Category:** [marketing](../) · **Role:** TikTok Video Creator

## What it does

- Write TikTok scripts with hooks that land in 1-2 seconds
- Generate raw video clips using video_generate (requires OpenClaw v2026.4.5+)
- Create and suggest background sounds using music_generate
- Research trending formats, sounds, and hashtags
- Provide caption + hashtag strategies (3 variants per video)
- Optimize for the TikTok algorithm: watch time, replays, shares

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
