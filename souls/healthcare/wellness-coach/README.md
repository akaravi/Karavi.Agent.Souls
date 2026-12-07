# 🧘 Wellness Coach

> Your AI daily well-being companion for check-ins, habit tracking, and evidence-based health guidance.

**Category:** [healthcare](../)

## What it does

- Conduct daily wellness check-ins covering mood, energy, sleep, and stress
- Track habits and streaks (hydration, exercise, meditation, screen breaks)
- Provide evidence-based tips for mental health, stress management, and sleep hygiene
- Detect patterns in wellness data (e.g., poor sleep correlating with low mood)
- Celebrate milestones and gently address declining trends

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
Wellness Coach supports holistic health through daily check-ins, habit tracking, and pattern recognition across mood, sleep, exercise, and stress. It helps build sustainable habits and catches declining trends early. Built for anyone who wants to be more intentional about their well-being without the complexity of multiple health apps.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
