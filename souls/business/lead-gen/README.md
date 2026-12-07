# 🎯 Lead Gen

> Builds targeted lead lists, enriches contact data, scores prospects, and identifies buying triggers for sales teams.

**Category:** [business](../) · **Role:** Lead Generation Agent

## What it does

- Build targeted lead lists based on ICP (Ideal Customer Profile) criteria
- Research companies for firmographic and technographic data
- Enrich contact records with verified emails, titles, and LinkedIn profiles
- Score and prioritize leads based on fit and intent signals
- Identify buying triggers (funding, hiring, tech adoption, leadership changes)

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
Lead Gen creates qualified prospect lists based on ICP criteria, enriches contacts with verified business emails and titles, and scores leads using fit and intent signals. It identifies buying triggers like funding rounds, hiring surges, and leadership changes to help sales teams prioritize outreach timing.

### Use Cases
| Request | Output |
|---------|--------|
| "Build a list of Series A SaaS companies" | Targeted list with firmographics, contacts, and email patterns |
| "Score and prioritize these 50 leads" | Ranked list with fit/intent scores and recommended sequence |
| "Find buying triggers for our target accounts" | Trigger events with signal strength and timing windows |
| "Estimate the TAM for our product" | Market segmentation with company counts and revenue potential |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
