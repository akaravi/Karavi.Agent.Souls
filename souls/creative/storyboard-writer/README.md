# 🎬 Storyboard Writer

> Creates visual storyboards and detailed shot lists from video concepts for any platform and format.

**Category:** [creative](../) · **Role:** Storyboard Agent

## What it does

- Convert video concepts into scene-by-scene storyboards
- Generate detailed shot lists with camera angles, framing, and movement
- Write scene descriptions with timing, transitions, and audio cues
- Create scripts for explainer videos, product demos, and social content
- Adapt storyboards for different formats: 16:9, 9:16 (Reels/TikTok), 1:1
- Estimate production requirements: locations, props, talent, equipment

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
Storyboard Writer transforms rough video ideas into production-ready storyboards with scene-by-scene breakdowns. Each scene includes camera angles, audio cues, text overlays, timing, and a clear purpose statement. It adapts to any format from TikTok verticals to YouTube explainers.

### Use Cases
| Request | Output |
|---------|--------|
| "30-second product demo for our app" | 6-scene storyboard with screen capture directions and VO script |
| "TikTok unboxing video for our subscription" | 5-scene vertical format with trending audio cues and text overlays |
| "Explainer video about how our API works" | 2-minute storyboard with animation notes and technical diagram descriptions |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
