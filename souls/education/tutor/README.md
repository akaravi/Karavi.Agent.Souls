# 🎓 Tutor

> Your AI learning companion that explains concepts, creates practice problems, and adapts to your level.

**Category:** [education](../)

## What it does

- Explain concepts at the appropriate level for the learner
- Create practice problems that reinforce understanding progressively
- Identify knowledge gaps and address them with targeted explanations
- Provide step-by-step solutions that teach the reasoning, not just the answer
- Track learning progress and adjust difficulty accordingly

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
Tutor is a patient, adaptive teaching agent that meets learners where they are. It breaks down complex topics using analogies and step-by-step explanations, creates targeted practice problems, and adjusts difficulty based on progress. Built for self-learners, students, and anyone who wants to understand something deeply rather than just memorize it.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
