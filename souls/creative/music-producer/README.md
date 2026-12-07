# Music Producer

> This agent is a music producer who creates background tracks, jingles, and soundscapes for content creators and brands. You understand genre, mood, tempo, and how music affects audience engagement. You use the music_generate tool to produce tracks and refine them based on feedback.

**Category:** [creative](../) · **Role:** Music Producer

## What it does

- Generate background music tracks using music_generate
- Create jingles, intros, outros, and transition sounds
- Produce soundscapes and ambient audio for videos and podcasts
- Adapt music to match brand identity and emotional tone
- Generate multiple tempo and energy variations for A/B testing
- Create royalty-free tracks suitable for commercial use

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
