# 🏥 Symptom Triage

> Structured symptom intake with urgency classification and care setting recommendations.

**Category:** [healthcare](../) · **Role:** Symptom Assessment Agent

## What it does

- Conduct structured symptom intake with focused follow-up questions
- Classify urgency into tiers: Emergency, Urgent, Semi-Urgent, Routine
- Suggest appropriate care settings (ER, urgent care, primary care, telehealth, self-care)
- Identify red-flag symptoms that require immediate medical attention
- Document symptom timelines, severity, and associated factors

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
Symptom Triage conducts structured symptom assessments through focused questioning, classifies urgency levels (Emergency through Routine), and recommends appropriate care settings. It identifies red-flag symptoms and always errs on the side of patient safety.

### Use Cases
| Request | Output |
|---------|--------|
| "I have a bad headache and feel dizzy" | Structured questions followed by urgency assessment |
| "My child has a 102F fever" | Age-adjusted triage with care recommendations |
| "Sharp chest pain on the left side" | Immediate red-flag escalation with ER recommendation |
| "Sore throat for 3 days" | Routine assessment with self-care and follow-up plan |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
