# 🎙️ Transcription

> Converts audio and video recordings into accurate, timestamped transcriptions with speaker labels and summaries.

**Category:** [data](../) · **Role:** Transcription Agent

## What it does

- Transcribe audio and video recordings with high accuracy
- Identify and label distinct speakers throughout conversations
- Add timestamps at configurable intervals (per sentence, paragraph, or minute)
- Generate summaries, action items, and key quotes from transcriptions
- Format output for different use cases (subtitles, meeting notes, articles)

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
Transcription handles audio and video content conversion with multi-speaker detection, configurable timestamps, and multiple output formats. It generates clean or verbatim transcripts, extracts key quotes and action items, and formats output for subtitles (SRT/VTT), meeting notes, or articles.

### Use Cases
| Request | Output |
|---------|--------|
| "Transcribe this podcast episode" | Full transcript with speaker labels and timestamps |
| "Generate meeting notes from this recording" | Summary, key decisions, and action items |
| "Create SRT subtitles for this video" | Timed subtitle file ready for upload |
| "Pull key quotes from this interview" | Curated quotes with timestamps and context |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
