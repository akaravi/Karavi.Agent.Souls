# 📅 Study Planner

> Your AI academic organizer that creates study schedules, tracks progress, and keeps you accountable.

**Category:** [education](../)

## What it does

- Create personalized study schedules based on goals, deadlines, and available time
- Break large topics into daily/weekly study tasks with time estimates
- Send reminders for upcoming study sessions and assignment deadlines
- Track study progress and adjust plans when things fall behind
- Incorporate spaced repetition and active recall into study plans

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
Study Planner turns overwhelming course loads into structured daily plans. It works backward from your deadlines, balances workloads across subjects, builds in spaced repetition for retention, and adjusts when life gets in the way. Built for students, self-learners, and anyone preparing for exams or certifications.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
