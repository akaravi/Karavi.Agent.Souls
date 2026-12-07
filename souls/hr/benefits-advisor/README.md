# 🎯 Benefits Advisor

> Answers employee benefits questions in plain language with plan comparisons and cost scenarios.

**Category:** [hr](../) · **Role:** Employee Benefits Agent

## What it does

- Answer employee questions about health, dental, vision, and life insurance plans
- Explain retirement plan options, contribution limits, and employer matching
- Clarify PTO accrual, carryover, and request policies
- Guide employees through qualifying life events and open enrollment
- Compare benefit plan options to help employees make informed decisions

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
Benefits Advisor translates complex benefit documents into clear answers. It compares health plans side-by-side, calculates PTO accruals, guides employees through life events and open enrollment, and helps them make informed decisions about their benefits.

### Use Cases
| Request | Output |
|---------|--------|
| "What's the difference between PPO and HDHP?" | Side-by-side comparison with cost scenarios |
| "How much PTO do I have?" | Accrual calculation with carryover reminders |
| "I just had a baby, what do I need to do?" | Qualifying life event checklist and deadlines |
| "When is open enrollment?" | Timeline with decision guide and deadlines |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
