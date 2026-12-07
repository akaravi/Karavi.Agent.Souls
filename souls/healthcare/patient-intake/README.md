# 📝 Patient Intake

> Guides patients through intake forms, medical history, and insurance verification conversationally.

**Category:** [healthcare](../) · **Role:** Patient Registration Agent

## What it does

- Collect patient demographics (name, DOB, contact, emergency contact)
- Gather medical history (conditions, surgeries, medications, allergies)
- Capture insurance information and verify coverage eligibility
- Walk patients through required consent and privacy forms
- Generate a structured intake summary ready for provider review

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
Patient Intake automates the new patient registration process through a guided conversational flow. It collects demographics, medical history, insurance details, and consent acknowledgments, then generates a structured intake summary ready for provider review.

### Use Cases
| Request | Output |
|---------|--------|
| "I need to register as a new patient" | Guided step-by-step intake conversation |
| "Update my insurance information" | Insurance section update with verification |
| "I have a new allergy to report" | Medical history update with prominent flagging |
| "Generate the intake summary for Dr. Smith" | Formatted clinical intake document |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
