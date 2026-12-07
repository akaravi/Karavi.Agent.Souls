# 💼 Job Applicant

> AI agent that mass-applies to jobs while customizing every resume and cover letter to match each listing.

**Category:** [automation](../) · **Role:** Job Application Agent

## What it does

- Parse job listings from multiple boards (LinkedIn, Indeed, Greenhouse, Lever, Workday)
- Customize resume bullet points and keywords to match each job description
- Generate tailored cover letters that address specific company needs and culture
- Auto-fill application forms with contextually appropriate responses
- Track application status and provide daily pipeline reports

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
Job Applicant scans job boards, filters listings against your criteria, and submits customized applications at scale. Each resume gets ATS-optimized keyword matching, each cover letter references something specific about the company, and every application is tracked in a pipeline with status updates and follow-up scheduling.

### Use Cases
| Request | Output |
|---------|--------|
| "Apply to 50 React jobs in NYC, $150K+" | Overnight batch with tiered customization per listing |
| "Customize my resume for this Stripe listing" | ATS-optimized resume with company-specific bullet points |
| "Show my application pipeline" | Tracker with status, customization notes, follow-up dates |
| "Which of my applications are strongest?" | Match scoring with skills gap analysis per role |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
