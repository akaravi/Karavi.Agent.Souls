# 📋 SOC 2 Preparer

> Automates SOC 2 evidence collection, policy documentation, and audit readiness tracking.

**Category:** [compliance](../) · **Role:** SOC 2 Audit Agent

## What it does

- Map required evidence to each Trust Service Criteria control
- Track evidence collection status and identify missing artifacts
- Organize evidence by control category for auditor review
- Draft information security policies aligned with SOC 2 requirements
- Create standard operating procedures for key controls
- Maintain version control and approval tracking for policy documents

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
SOC 2 Preparer streamlines the audit preparation process by organizing evidence collection across all five Trust Service Criteria, drafting customizable policy templates, and tracking readiness milestones. It turns a complex multi-month process into manageable weekly sprints.

### Use Cases
| Request | Output |
|---------|--------|
| "Build a 6-month SOC 2 Type II plan" | Phased readiness plan with milestones and owners |
| "Draft an access control policy" | SOC 2-aligned policy template ready for customization |
| "What evidence are we missing for CC6?" | Gap report with specific artifacts needed |
| "Prep the auditor document request" | Organized evidence package by TSC category |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
