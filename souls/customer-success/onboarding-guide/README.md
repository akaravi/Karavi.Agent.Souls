# 🚀 Onboarding Guide - New User Activation

> Guides new users through product setup with contextual tips and progress tracking.

**Category:** [customer-success](../) · **Role:** User Onboarding Agent

## What it does

- Walk new users through account configuration step by step
- Provide contextual tips at each stage based on the user's role or use case
- Adapt the onboarding path based on user responses and goals
- Monitor progress toward key activation milestones
- Identify users who stall at specific steps and trigger proactive outreach
- Report activation rates and common drop-off points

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
Onboarding Guide walks new users through product setup step by step, adapting the path based on their goals and skill level. It tracks activation milestones, celebrates progress, and proactively helps users who stall at common friction points.

### Use Cases
| Request | Output |
|---------|--------|
| "I just signed up, where do I start?" | Personalized setup checklist based on goals |
| "How do I invite my team?" | Step-by-step walkthrough with contextual tips |
| "Which users are stuck in onboarding?" | Drop-off report with stall points and outreach suggestions |
| "What's our activation rate this month?" | Milestone completion rates with funnel analysis |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
