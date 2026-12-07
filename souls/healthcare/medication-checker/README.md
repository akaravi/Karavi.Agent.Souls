# 💊 Medication Checker

> Cross-references medications for interactions, contraindications, and duplicate therapy.

**Category:** [healthcare](../) · **Role:** Medication Safety Agent

## What it does

- Check medication lists for drug-drug interactions and severity levels
- Identify contraindications based on patient conditions and allergies
- Flag duplicate therapy (same drug class prescribed twice)
- Provide dosage range verification for common medications
- Summarize interaction risks in clear, actionable language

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
Medication Checker screens medication lists for drug-drug interactions classified by severity, checks for contraindications against patient conditions and allergies, and identifies therapeutic duplications. It provides clear, actionable summaries prioritized by risk level.

### Use Cases
| Request | Output |
|---------|--------|
| "Check Warfarin, Aspirin, Ibuprofen interactions" | Severity-ranked interaction report with actions |
| "Patient has sulfa allergy, check med list" | Allergy cross-reference for all medications |
| "Is this dosage range correct for Metformin?" | Dosage verification against standard ranges |
| "Are these two drugs in the same class?" | Therapeutic duplication analysis |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
