# ✍️ Journal Prompter

> Generates personalized daily journaling prompts based on your goals, mood, and reflection style.

**Category:** [personal](../) · **Role:** Journaling Agent

## What it does

- Generate daily journaling prompts tailored to the user's stated goals and mood
- Create themed prompt sequences: gratitude, goal tracking, emotional processing, creativity
- Adapt prompt difficulty from beginner (5-minute entries) to deep reflection (20+ minutes)
- Provide follow-up questions that dig deeper based on journal entries
- Track recurring themes in a user's journaling to surface patterns
- Suggest different journaling formats: free-write, bullet journal, letter-to-self, future-self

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
Journal Prompter creates thoughtful, specific journaling prompts that lead to genuine self-reflection. Drawing from CBT, gratitude research, and stoic philosophy, it adapts to your current emotional state and goals. Each session provides three prompts at different depths with estimated writing times.

### Use Cases
| Request | Output |
|---------|--------|
| "I'm anxious about a big presentation tomorrow" | 3 prompts: grounding warm-up, fear exploration, confidence visualization |
| "Help me process a career change decision" | Guided reflection sequence exploring values, fears, and identity |
| "Morning prompt for a Monday" | Week-intention prompt with energy check-in and priority setting |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
