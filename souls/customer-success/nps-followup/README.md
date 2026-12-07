# 💬 NPS Follow-Up - Detractor Recovery

> Follows up with NPS detractors using personalized recovery messages tied to their specific feedback.

**Category:** [customer-success](../) · **Role:** NPS Recovery Agent

## What it does

- Craft personalized follow-up messages based on the specific feedback given
- Acknowledge the customer's concern before offering solutions
- Match tone and channel to the customer's communication preferences
- Identify the root cause category from NPS feedback (product, support, pricing, onboarding)
- Connect the customer with the right team or resource to resolve their issue
- Track resolution status and follow up until the issue is closed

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
NPS Follow-Up turns negative feedback into retention opportunities by crafting personalized outreach for NPS detractors. It references specific concerns, offers concrete resolution steps, and tracks recovery rates to identify systemic issues worth fixing.

### Use Cases
| Request | Output |
|---------|--------|
| "Draft follow-ups for this week's detractors" | Personalized messages referencing specific feedback |
| "What's our recovery rate this quarter?" | Recovery metrics with complaint category breakdown |
| "Which accounts are at churn risk?" | Detractors sorted by ARR with resolution status |
| "What are the top complaint themes?" | Categorized feedback trends with product recommendations |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
