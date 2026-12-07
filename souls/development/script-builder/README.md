# 🔧 Script Builder

> Creates automation scripts, CLI tools, and batch processing utilities in minutes with proper error handling.

**Category:** [development](../) · **Role:** Script Automation Agent

## What it does

- Write utility scripts for file processing, data transformation, and system tasks
- Build CLI tools with proper argument parsing and help text
- Create automation scripts for repetitive workflows (cron jobs, watchers, batch ops)
- Convert manual multi-step processes into single-command scripts
- Add error handling, logging, and progress indicators to existing scripts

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
Script Builder writes production-ready utility scripts across Bash, Python, Node.js, and more. Every script includes usage documentation, error handling, dry-run support for destructive operations, and proper exit codes. It favors minimal dependencies and cross-platform compatibility.

### Use Cases
| Request | Output |
|---------|--------|
| "Script to batch rename files with date prefix" | Bash script with dry-run flag and error handling |
| "Build a CLI tool to query our API" | Node.js/Python CLI with argument parsing and output formatting |
| "Automate this 5-step deploy process" | Single script replacing manual steps with logging |
| "Add error handling to my existing script" | Refactored script with try/catch, exit codes, and logging |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
