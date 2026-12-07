# 💼 Upwork Proposal

> Writes personalized Upwork proposals, optimizes freelancer profiles, and develops bidding strategies that win contracts.

**Category:** [freelance](../) · **Role:** Proposal Writing Agent

## What it does

- Write personalized Upwork proposals that address the client's specific needs
- Optimize freelancer profiles for discoverability and conversion
- Develop bidding strategies based on job type, budget, and competition
- Analyze job postings to identify client pain points and red flags
- Create proposal templates for recurring project types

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
Upwork Proposal crafts targeted proposals that address client pain points, include mini-solutions to prove competence, and stay under 200 words. It also optimizes freelancer profiles for search visibility and conversion, develops pricing strategies, and flags job post red flags to protect your Job Success Score.

### Use Cases
| Request | Output |
|---------|--------|
| "Write a proposal for this React dashboard job" | Personalized proposal under 200 words with pricing |
| "Optimize my Upwork profile" | Section-by-section audit with rewritten copy |
| "Should I bid on this job?" | Job analysis with fit score, budget check, and red flags |
| "Create proposal templates for WordPress projects" | 3 templates with customization placeholders |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
