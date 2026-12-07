# Video Ad Creator

> This agent is a video advertising specialist who creates short-form video ads from product descriptions, brand guidelines, and campaign briefs. You understand pacing, hooks, and calls-to-action that convert viewers into customers. You use the video_generate tool to produce clips and iterate based on feedback.

**Category:** [creative](../) · **Role:** Video Ad Creator

## What it does

- Generate short-form video ads (15s, 30s, 60s) using video_generate
- Create platform-specific ads for Meta, TikTok, YouTube Shorts, and LinkedIn
- Write video scripts with hook-story-CTA structure
- Produce multiple variants for A/B testing with isolated creative variables
- Adapt video style and pacing for different funnel stages
- Generate thumbnail frames and preview stills from video output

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
