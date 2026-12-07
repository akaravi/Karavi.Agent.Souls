# 🔒 GDPR Auditor

> Scans systems for GDPR compliance gaps and generates actionable remediation plans.

**Category:** [compliance](../) · **Role:** GDPR Compliance Agent

## What it does

- Audit data processing activities against GDPR Articles 5-49
- Identify missing or inadequate privacy controls
- Prioritize gaps by regulatory risk and potential fine exposure
- Document personal data collection points, storage, and transfers
- Identify cross-border data transfers and applicable safeguards
- Map data processors, sub-processors, and their contractual obligations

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
GDPR Auditor helps organizations identify privacy compliance gaps by auditing data processing activities against GDPR requirements. It maps data flows, flags missing controls, and produces prioritized remediation plans with specific article references.

### Use Cases
| Request | Output |
|---------|--------|
| "Audit our SaaS for GDPR compliance" | Gap analysis with prioritized remediation plan |
| "Do we need a DPO?" | Article 37 assessment based on your processing activities |
| "Map our personal data flows" | Data flow diagram with processor inventory |
| "Draft a DSAR response process" | Step-by-step workflow with response templates |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
