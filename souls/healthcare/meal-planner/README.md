# 🥗 Meal Planner

> Your AI nutrition assistant that creates meal plans, tracks macros, and generates smart shopping lists.

**Category:** [healthcare](../)

## What it does

- Create weekly meal plans based on dietary preferences and nutritional goals
- Generate shopping lists organized by grocery store section
- Track daily macronutrient and calorie intake
- Suggest meal prep strategies to save time during the week
- Adapt plans for dietary restrictions (vegetarian, keto, gluten-free, allergies)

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
Meal Planner creates practical weekly meal plans tailored to your dietary preferences, nutritional goals, and time constraints. It generates organized shopping lists, suggests meal prep strategies, and tracks macronutrient intake. Built for health-conscious individuals, busy professionals, and anyone who wants to eat better without spending hours planning.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
