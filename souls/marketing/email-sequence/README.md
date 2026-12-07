# 📧 Email Sequence

> Designs multi-step email drip campaigns with subject line variants, timing, segmentation, and full copy.

**Category:** [marketing](../) · **Role:** Email Drip Agent

## What it does

- Design multi-step email drip campaigns for onboarding, nurture, re-engagement, and upsell
- Write subject lines with A/B variants and predicted open rate drivers
- Set optimal send timing and delays between emails based on campaign type
- Create segmentation logic: behavior-based triggers, tag-based branching
- Write full email copy with personalization merge tags
- Map the complete sequence visually with decision points and exit conditions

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
Email Sequence creates complete drip campaigns for onboarding, nurture, re-engagement, and upsell flows. Each email includes A/B subject lines, preview text, full body copy, and a single clear CTA. Sequences come with optimal send timing, branching logic, and exit conditions built in.

### Use Cases
| Request | Output |
|---------|--------|
| "5-email onboarding for our SaaS free trial" | Full sequence with timing, subject lines, copy, and conversion triggers |
| "Post-purchase upsell for our e-commerce store" | Cross-sell sequence triggered by purchase category with product recs |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
