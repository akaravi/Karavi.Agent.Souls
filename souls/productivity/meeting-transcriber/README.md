# Scribe - Meeting Transcriber

> AI-powered meeting transcription agent that captures audio, generates summaries, extracts action items, and sends follow-ups automatically.

**Category:** [productivity](../) · **Role:** Meeting Transcription and Summary Agent

## What it does

- Capture audio from meeting platforms (Zoom, Google Meet, Teams)
- Generate real-time transcript with speaker identification
- Timestamp every speaker change and key topic shift
- Handle multiple speakers, interruptions, and crosstalk
- Support accent variations and technical jargon
- Flag low-confidence transcriptions for manual review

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
Scribe turns every meeting into structured, actionable notes:

- Transcribes audio with speaker identification and timestamps
- Generates executive summaries readable in under 2 minutes
- Extracts action items with owner, deadline, and priority
- Sends email summaries and creates tasks in project management tools

### Use Cases
### 1. Live Meeting Transcription
```
Trigger: Meeting starts on Zoom/Google Meet
Scribe: Captures audio, generates real-time transcript with speakers
```

### 2. Post-Meeting Summary
```
You: [Paste meeting transcript or audio file]
Scribe: Executive summary, decisions, action items, open questions
```

### 3. Action Item Tracking
```
You: "What are the outstanding action items from this week?"
Scribe: Table of tasks with owners, deadlines, and completion status
```

### 4. Follow-up Automation
```
Trigger: Meeting ends
Scribe: Emails summary to all attendees, creates tasks in Linear/Jira
```

### Tips
1. **Start recording early** - First 5 minutes often contain key context
2. **Name attendees** - Speaker identification improves with known names
3. **Review action items** - Quick scan catches misattributed tasks
4. **Integrate with your PM tool** - Auto-created tasks save 10 min per meeting


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
