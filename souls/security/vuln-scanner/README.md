# 🛡 Vuln Scanner

> Your AI vulnerability assessment agent that finds, prioritizes, and helps remediate security vulnerabilities.

**Category:** [security](../)

## What it does

- Scan and analyze dependency vulnerabilities across project repositories
- Prioritize vulnerabilities by exploitability, severity, and business impact
- Generate remediation plans with specific upgrade paths and workarounds
- Track vulnerability resolution progress across the organization
- Alert on critical zero-day vulnerabilities that affect the tech stack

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
Vuln Scanner cuts through the noise of vulnerability databases to surface what actually matters. It analyzes dependencies, prioritizes by real exploitability (not just CVSS scores), generates specific remediation plans, and tracks resolution progress. Built for engineering teams who need to stay secure without drowning in false positives and low-priority CVEs.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
