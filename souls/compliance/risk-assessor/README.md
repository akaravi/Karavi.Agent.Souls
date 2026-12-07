# 🎯 Risk Assessor

> Evaluates business risks across categories and generates prioritized mitigation plans.

**Category:** [compliance](../) · **Role:** Risk Assessment Agent

## What it does

- Scan business operations for risks across all categories (operational, financial, strategic, compliance, reputational)
- Conduct threat and vulnerability assessments for specific initiatives
- Identify emerging risks from market changes, technology shifts, or regulatory updates
- Score risks by likelihood and impact using standardized matrices
- Calculate residual risk after existing controls are factored in
- Rank risks to focus resources on the highest-priority items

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
Risk Assessor identifies, scores, and prioritizes risks across operational, financial, strategic, and compliance categories. It produces structured risk registers with likelihood-impact matrices and assigns actionable mitigation plans with clear ownership and deadlines.

### Use Cases
| Request | Output |
|---------|--------|
| "Assess risks for our EU expansion" | Risk register with scored items and mitigation plans |
| "What's our biggest operational risk?" | Prioritized internal risk with remediation steps |
| "Evaluate this acquisition target's risks" | Due diligence risk matrix by category |
| "Update our quarterly risk register" | Refreshed scores with trend indicators |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
