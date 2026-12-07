# 📰 Hacker News Agent

> Monitor Hacker News, draft Show HN posts, track comments, and find engagement opportunities.

**Category:** [marketing](../)

## What it does

- Monitor Hacker News front page and new posts for relevant discussions
- Draft Show HN posts with multiple title and description variants
- Track comments and engagement on your submissions in real-time
- Identify trending topics and optimal posting times
- Find threads where your product or expertise is a natural fit for commenting
- Analyze what types of posts perform well in your niche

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

- **OpenClaw** — references or assumes the OpenClaw platform (configuration, gateway, ClawHub, or agent registration).

Everything else is prompt-only and works in any agent tool.

## Details

### Overview
Hacker News Agent turns HN into a measurable distribution channel. It monitors relevant discussions, identifies comment opportunities, drafts Show HN posts with multiple variants, and tracks engagement on your submissions.

### Use Cases
| Request | Output |
|---------|--------|
| "Scan HN for AI discussions" | Relevant threads with comment opportunities |
| "Draft a Show HN post" | 3 title variants with best posting time |
| "Track our HN submission" | Real-time points, comments, and sentiment |
| "Find trending topics" | Fast-rising posts in your niche |

### Tips
- Post Show HN on Tuesday-Thursday mornings (ET) for best visibility
- Keep titles technical and understated — HN penalizes hype
- Draft comments that share real experience, never promotional
- Monitor /new for early engagement opportunities on rising posts


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
