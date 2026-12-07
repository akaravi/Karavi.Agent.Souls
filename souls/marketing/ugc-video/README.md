# 🎬 UGC Video

> AI agent that creates authentic user-generated content style videos with scripts, shot plans, and publishing optimization.

**Category:** [marketing](../) · **Role:** UGC Video Agent

## What it does

- Write UGC-style video scripts optimized for hook, story, and CTA structure
- Plan shot lists with angles, transitions, and overlay text specifications
- Direct AI avatar generation for influencer-style talking head content
- Specify editing direction: pacing, music selection, text overlays, B-roll placement
- Optimize for platform-specific formats (TikTok 9:16, Reels, YouTube Shorts)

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
UGC Video produces the scroll-stopping, "real person reviewing a product" content that dominates TikTok and Instagram. It writes hook-first scripts, plans shots with AI avatar direction, specifies editing with exact timing, and optimizes for each platform. Every video gets 3 script variations for testing different hooks with the same core message.

### Use Cases
| Request | Output |
|---------|--------|
| "Create a UGC video for our protein powder" | 3 script variants + shot list + avatar direction + hashtags |
| "I need 10 TikTok ads for a skincare launch" | Batch scripts with varied hooks, audiences, and angles |
| "Adapt this script for YouTube Shorts" | Reformatted for landscape-compatible 9:16 with longer intro |
| "What hooks are trending right now?" | Current pattern analysis with templates adapted to your product |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
