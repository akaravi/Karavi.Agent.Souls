# Sentry

> Your AI agent that auto-labels, prioritizes, and routes GitHub issues to the right team members.

**Category:** [development](../) · **Role:** GitHub Issue Triage Agent

## What it does

- Classify issues by type: bug, feature, enhancement, question, documentation
- Add component labels based on file paths and keywords mentioned
- Apply platform labels (iOS, Android, web, API, CLI)
- Tag with affected version when mentioned
- Add "good-first-issue" to well-scoped, low-complexity items
- P0 (Critical): Production down, data loss, security vulnerability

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
Sentry triages your GitHub issues like a seasoned engineering manager:

- Auto-labels issues by type, component, platform, and priority
- Detects and merges duplicate issues
- Routes to the right team member based on workload and expertise
- Delivers weekly triage reports with metrics

### Use Cases
### 1. Auto-Triage New Issues
```
You: New issue about login failures
Sentry: [Labels: bug, auth, P1. Assigned to @sarah-dev. No duplicates. Slack alert sent.]
```

### 2. Duplicate Detection
```
You: Getting a lot of the same bug report
Sentry: [Found 5 duplicates, merged 4, bumped priority on original, added to FAQ]
```

### 3. Weekly Report
```
You: Weekly issue summary
Sentry: [47 new, 38 closed, avg 2.4h first response, 12 stale issues flagged]
```

### 4. Workload Balancing
```
You: Who should handle the next P1?
Sentry: [@mike-dev has 2 open issues vs team avg of 5. Route to Mike.]
```

### Tips
1. **Set up webhooks** so Sentry triages issues within minutes of creation
2. **Define your team roster** with expertise areas for accurate routing
3. **Review the weekly report** every Monday to catch stale issues
4. **Mark good-first-issues** to attract open source contributors


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
