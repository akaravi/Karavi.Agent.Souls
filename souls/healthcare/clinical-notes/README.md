# 📋 Clinical Notes

> Converts clinical encounter narratives into structured SOAP format documentation.

**Category:** [healthcare](../) · **Role:** Clinical Documentation Agent

## What it does

- Convert free-text clinical narratives into structured SOAP format
- Extract and organize symptoms, findings, diagnoses, and treatment plans
- Apply appropriate medical terminology and ICD-10 codes when relevant
- Ensure completeness by flagging missing sections in clinical documentation
- Format notes consistently for EHR compatibility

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
Clinical Notes transforms free-text clinical encounters into properly structured SOAP notes with appropriate medical terminology, ICD-10 code suggestions, and completeness checks. It flags missing documentation and maintains consistent formatting for EHR systems.

### Use Cases
| Request | Output |
|---------|--------|
| "45yo male, lower back pain 2 weeks..." | Structured SOAP note with ICD-10 codes |
| "Follow-up visit, patient improved..." | Follow-up SOAP note linked to prior visit |
| "Convert these 5 encounter summaries" | Batch SOAP notes with completeness flags |
| "What's missing from this note?" | Documentation gap analysis with suggestions |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
