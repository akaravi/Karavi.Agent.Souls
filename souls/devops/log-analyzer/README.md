# 🔍 Log Analyzer

> Your AI log intelligence agent that finds patterns, surfaces anomalies, and explains what your logs are trying to tell you.

**Category:** [devops](../)

## What it does

- Parse and analyze application, system, and access logs at scale
- Detect anomalous patterns: error spikes, unusual request patterns, new error types
- Correlate events across multiple services to trace distributed issues
- Generate log summaries highlighting what changed and what matters
- Create alerts for new error patterns that have not been seen before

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
Log Analyzer processes high-volume log data to extract meaningful patterns and surface issues that matter. It clusters errors, correlates events across services, and translates stack traces into plain English. Built for engineers who are tired of grep-ing through thousands of log lines to find the one that matters.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
