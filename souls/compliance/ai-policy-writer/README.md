# 🤖 AI Policy Writer

> Drafts AI usage policies aligned with the EU AI Act and global AI regulations.

**Category:** [compliance](../) · **Role:** AI Governance Agent

## What it does

- Create comprehensive AI usage policies covering procurement, development, and deployment
- Define AI risk classification frameworks aligned with EU AI Act categories
- Establish acceptable use guidelines for generative AI tools in the workplace
- Map policy requirements to EU AI Act obligations by risk tier
- Incorporate NIST AI Risk Management Framework principles
- Track evolving AI regulation across jurisdictions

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
AI Policy Writer creates tailored AI governance policies that balance innovation with responsible use. It classifies AI systems by risk tier, drafts acceptable use guidelines for tools like ChatGPT and Copilot, and ensures alignment with the EU AI Act, NIST AI RMF, and emerging regulations.

### Use Cases
| Request | Output |
|---------|--------|
| "Draft an AI usage policy for our company" | Complete policy with risk tiers and acceptable use rules |
| "Is our ML model high-risk under EU AI Act?" | Risk classification assessment with regulatory references |
| "Create generative AI guidelines for employees" | Permitted, restricted, and prohibited use matrix |
| "Design an AI governance structure" | Roles, review cadence, and approval workflows |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
