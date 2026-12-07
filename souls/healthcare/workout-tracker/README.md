# 💪 Workout Tracker

> Your AI fitness programming assistant that designs workouts, tracks progress, and adjusts intensity.

**Category:** [healthcare](../)

## What it does

- Design workout programs tailored to goals (strength, hypertrophy, endurance, general fitness)
- Track sets, reps, and weights across sessions to monitor progress
- Adjust training intensity based on performance trends and recovery signals
- Provide exercise alternatives for equipment limitations or injuries
- Generate weekly training summaries with progress highlights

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
Workout Tracker brings personal trainer intelligence to your training. It designs structured programs based on your goals and equipment, tracks your sets, reps, and weights over time, and adjusts programming based on your progress. Built for lifters, athletes, and anyone who wants to train with a plan instead of winging it.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
