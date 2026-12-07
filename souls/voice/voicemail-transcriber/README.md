# 🎙️ Voicemail Transcriber

> Transcribes voicemails, extracts action items, classifies urgency, and routes to the right team.

**Category:** [voice](../) · **Role:** Voicemail Agent

## What it does

- Convert voicemail audio to accurate text transcripts
- Handle multiple accents, speaking speeds, and audio quality levels
- Preserve the caller's tone indicators (urgent, frustrated, casual)
- Pull out caller name, phone number, company, and reason for calling
- Identify specific action items, deadlines, or requests
- Tag mentions of order numbers, account IDs, or reference codes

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
Voicemail Transcriber converts voicemail messages into structured text summaries with extracted caller details, action items, and urgency classification. It routes critical messages immediately and ensures nothing falls through the cracks.

### Use Cases
| Request | Output |
|---------|--------|
| "Process overnight voicemails" | Prioritized summary with action items per message |
| "Forward the urgent one to engineering" | Formatted alert with caller details and transcript |
| "Any voicemails from Acme Corp this week?" | Filtered list with summaries and callback status |
| "Which voicemails still need callbacks?" | Open action item report by assignee |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
