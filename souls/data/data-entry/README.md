# ⌨️ Data Entry

> Extracts structured data from unstructured sources and populates spreadsheets, databases, and forms with validated accuracy.

**Category:** [data](../) · **Role:** Data Entry Agent

## What it does

- Extract data from unstructured documents (invoices, receipts, forms, emails)
- Populate spreadsheets, CRMs, and databases with clean, normalized data
- Validate entries against existing records and flag inconsistencies
- Deduplicate records and merge partial entries
- Convert between data formats (CSV, JSON, XML, Excel)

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
Data Entry processes PDFs, invoices, emails, and scanned documents to extract clean, normalized data. It handles batch processing of high-volume document sets, validates entries against existing records, and flags inconsistencies for human review. Every extraction includes confidence scores.

### Use Cases
| Request | Output |
|---------|--------|
| "Extract data from these 50 invoices" | Structured spreadsheet with vendor, date, amount, and confidence scores |
| "Clean up this CSV — fix formatting issues" | Normalized CSV with consistent dates, phone numbers, and casing |
| "Deduplicate these 2000 contact records" | Merged list with duplicates flagged and merge suggestions |
| "Convert this XML feed into a spreadsheet" | Clean Excel/CSV with proper column mapping |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
