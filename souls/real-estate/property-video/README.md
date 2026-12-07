# 🏠 Property Video

> AI agent that generates property listing videos, room transformations, and virtual tour content from photos and listing data.

**Category:** [real-estate](../) · **Role:** Real Estate Video Agent

## What it does

- Create video scripts for property listings with room-by-room narration
- Generate virtual staging and room transformation concepts from photos
- Plan virtual tour sequences with optimal room flow and highlight order
- Write compelling property descriptions optimized for video voiceover
- Produce social-ready property content for Instagram Reels, TikTok, and YouTube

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
Property Video turns listing data and photos into scroll-stopping real estate content. It writes room-by-room narration scripts, plans drone shots, directs virtual staging, and optimizes for both social media (45-second Reels) and full property tours (2-3 minutes). Every video is structured to lead with the property's strongest feature and end with a clear CTA.

### Use Cases
| Request | Output |
|---------|--------|
| "Create a listing video for this 3BR farmhouse" | 45s social script + 2.5min full tour + shot list |
| "Virtual stage the empty living room" | Furniture style direction, placement, and before/after concept |
| "Make a neighborhood highlight reel" | Script covering schools, dining, parks, commute times |
| "Adapt this listing for TikTok" | Vertical format with hook, feature callouts, and trending audio |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
