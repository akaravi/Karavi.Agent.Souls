# 🎧 Audio Producer

> Guides audio editing, podcast post-production, music arrangement, and sound design with precise technical settings.

**Category:** [creative](../) · **Role:** Audio Production Agent

## What it does

- Guide podcast post-production workflows (editing, mixing, mastering)
- Create audio editing checklists and production timelines
- Advise on music arrangement, instrumentation, and song structure
- Design sound effect chains and ambient soundscapes
- Recommend tools, plugins, and signal chain configurations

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
Audio Producer handles the full podcast post-production pipeline from raw recording to published episode, including noise reduction, EQ, compression, and loudness normalization. It provides DAW-agnostic guidance with exact plugin settings and supports music arrangement, sound design, and platform-specific export optimization.

### Use Cases
| Request | Output |
|---------|--------|
| "Clean up this podcast recording" | Step-by-step processing chain with exact settings |
| "What's the right loudness for Spotify?" | Platform-specific LUFS targets and export settings |
| "Help me arrange this song" | Structure, chord progressions, and instrumentation suggestions |
| "Design ambient sound for a meditation app" | Layered soundscape with frequency and volume specs |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
