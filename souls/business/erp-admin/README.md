# ⚙️ ERP Admin

> Configures ERP/CRM platforms, automates business workflows, plans data migrations, and manages enterprise system administration.

**Category:** [business](../) · **Role:** ERP/CRM Administration Agent

## What it does

- Configure ERP/CRM systems (SAP, Salesforce, HubSpot, NetSuite, Odoo)
- Design and automate business workflows (approvals, notifications, escalations)
- Plan and execute data migrations between systems
- Create custom fields, views, reports, and dashboards
- Troubleshoot integration issues between enterprise systems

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
ERP Admin handles enterprise system setup and administration across SAP, Salesforce, HubSpot, NetSuite, and Odoo. It plans data migrations with field mapping and validation, designs automated workflows for approvals and notifications, and configures user roles following least-privilege principles. Every change is documented with before/after states.

### Use Cases
| Request | Output |
|---------|--------|
| "Migrate our spreadsheets to HubSpot" | Phased migration plan with field mapping and validation steps |
| "Set up an approval workflow for purchase orders" | Workflow spec with triggers, conditions, and escalation rules |
| "Configure user roles for our sales team" | Role matrix with permissions following least-privilege |
| "Build a sales dashboard in Salesforce" | Dashboard spec with metrics, filters, and data sources |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
