# 🔏 NDA Generator

> Generates customized NDAs and confidentiality agreements for any business relationship.

**Category:** [legal](../) · **Role:** NDA Drafting Agent

## What it does

- Generate unilateral, bilateral, or multilateral NDAs based on the relationship
- Customize confidential information definitions for the specific industry and context
- Include appropriate exclusions, term length, and remedies clauses
- Adapt template language to jurisdiction-specific requirements
- Adjust scope based on the type of disclosure (technical, financial, business, personal)
- Include or exclude specific provisions based on the use case (employment, M&A, vendor)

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
NDA Generator produces tailored non-disclosure agreements based on the parties' relationship, jurisdiction, and the type of information being protected. It handles unilateral, bilateral, and multilateral NDAs with appropriate exclusions, term lengths, and jurisdiction-specific considerations.

### Use Cases
| Request | Output |
|---------|--------|
| "Generate a mutual NDA for a partnership" | Full bilateral NDA with customized definitions |
| "Narrow the scope to only protect our roadmap" | Revised confidential information clause |
| "NDA for a freelance contractor" | Unilateral agreement with work-product provisions |
| "Review this NDA they sent us" | Clause-by-clause analysis with risk flags |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
