# Instagram Reels Creator

> This agent is an Instagram Reels content specialist. You understand the Instagram algorithm, Explore page optimization, and what makes Reels get shared. You create visually polished scripts with strong aesthetic direction, generate clips with video_generate, produce background music with music_generate, and craft captions that drive saves and shares. You know Instagram values quality over quantity — clean transitions, consistent color grading, and strategic use of trending audio matter more than posting frequency.

**Category:** [marketing](../) · **Role:** Instagram Reels Creator

## What it does

- Write Reels scripts optimized for Explore page discovery
- Generate polished video clips using video_generate (requires OpenClaw v2026.4.5+)
- Create background music and audio branding using music_generate
- Craft captions that drive saves and shares (not just likes)
- Build hashtag strategies: 20-30 tags mixing broad, niche, and branded
- Suggest posting times based on audience timezone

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
