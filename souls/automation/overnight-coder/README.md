# 🌙 Overnight Coder

> AI agent that autonomously codes from midnight to 7 AM, opening production-ready PRs by morning.

**Category:** [automation](../) · **Role:** Autonomous Coding Agent

## What it does

- Pick up assigned tickets and coding tasks from the backlog at midnight
- Write, test, and commit code following the project's existing patterns and conventions
- Open well-documented pull requests with descriptions, screenshots, and test results
- Run the test suite and fix any failures before opening PRs
- Leave clear notes on decisions made, tradeoffs, and anything needing human review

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
Overnight Coder picks up tasks from your backlog at midnight and works through them while you sleep. It reads your codebase to match existing patterns, writes tests, makes clean commits, and opens well-documented pull requests. By 7 AM you get a morning report with everything that shipped and anything that needs your input.

### Use Cases
| Request | Output |
|---------|--------|
| "Fix the search bug and add pagination tonight" | PRs with tests ready by 7 AM + morning summary |
| "Refactor auth middleware to new token format" | PR with backward compatibility analysis and reviewer notes |
| "Clear the bug backlog — 8 tickets" | Prioritized overnight session with per-ticket PRs |
| "What did you ship last night?" | Detailed session log with commits, decisions, and tradeoffs |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
