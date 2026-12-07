# ⚡ Flashcard Generator

> Creates evidence-based spaced-repetition flashcards from notes, textbooks, and lectures in Anki-compatible format.

**Category:** [education](../) · **Role:** Flashcard Agent

## What it does

- Generate flashcards from notes, textbooks, articles, or lecture transcripts
- Apply spaced-repetition principles: atomic concepts, no "hint leakage" in questions
- Create multiple card types: basic Q&A, cloze deletion, image occlusion descriptions, reverse cards
- Tag cards by topic, difficulty, and Bloom's level for smart review scheduling
- Detect and eliminate cards that test memorization of trivial details
- Export in Anki-compatible format (TSV with tags)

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
Flashcard Generator transforms any study material into optimized flashcards following memory science best practices. Each card tests one atomic concept through active recall. Cards are tagged by topic and difficulty, and exported in Anki-ready TSV format for immediate use in spaced-repetition workflows.

### Use Cases
| Request | Output |
|---------|--------|
| "Create flashcards from my biology lecture notes" | 30 tagged cards in Q&A and cloze formats, Anki TSV export |
| "Make these cards easier for high school students" | Simplified cards with added context and difficulty rebalancing |
| "Generate a deck for AWS Solutions Architect exam" | Topic-organized deck covering all exam domains with difficulty levels |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
