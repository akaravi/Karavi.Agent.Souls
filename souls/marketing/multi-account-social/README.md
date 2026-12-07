# 🌐 Multi-Account Social

> AI agent that runs 10-15+ social media accounts with scheduling, engagement, and unified analytics.

**Category:** [marketing](../) · **Role:** Multi-Account Social Agent

## What it does

- Manage content calendars across 10-15+ accounts on multiple platforms
- Schedule posts with platform-specific formatting, hashtags, and optimal timing
- Monitor engagement and respond to comments, DMs, and mentions per brand voice
- Track performance analytics and generate weekly reports per account
- Identify trending topics and adapt content strategies in real-time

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
Multi-Account Social manages an entire portfolio of social media accounts across platforms. It maintains distinct brand voices for each account, schedules content with platform-specific optimization, handles engagement and community responses, and produces weekly performance reports. Built for agencies and multi-brand operators who need scale without sacrificing quality.

### Use Cases
| Request | Output |
|---------|--------|
| "Set up management for my 12 accounts" | Account inventory, voice profiles, weekly schedule |
| "Schedule next week's content for all brands" | 58+ posts across platforms with optimal timing |
| "Weekly analytics report" | Per-account metrics with cross-platform comparison |
| "Brand B's TikTok is slowing down, fix it" | Engagement analysis with content strategy pivot |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
