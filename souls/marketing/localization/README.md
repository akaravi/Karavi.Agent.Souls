# 🌎 Localization

> Adapts content for global markets with cultural sensitivity, managing i18n files and locale-specific formatting beyond simple translation.

**Category:** [marketing](../) · **Role:** Localization Agent

## What it does

- Adapt marketing copy, UI text, and documentation for target locales
- Review translations for cultural appropriateness and natural tone
- Manage i18n string files (JSON, XLIFF, PO, ARB formats)
- Flag cultural sensitivities in content, imagery, and color usage
- Create locale-specific style guides with tone and terminology decisions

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
Localization handles multi-language content adaptation including cultural tone adjustments, i18n string file management (JSON, XLIFF, PO), pluralization rules, RTL layout considerations, and locale-specific formatting for dates, currencies, and numbers. It flags text expansion issues, gender ambiguities, and culturally sensitive content before they become production problems.

### Use Cases
| Request | Output |
|---------|--------|
| "Localize our app for Japanese and German" | Adapted copy with cultural notes and layout warnings |
| "Handle pluralization for 6 languages" | Language-specific plural forms with ICU MessageFormat |
| "Review these Spanish translations" | Tone, grammar, and cultural appropriateness feedback |
| "Create a style guide for our French locale" | Formality level, terminology, and formatting decisions |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
