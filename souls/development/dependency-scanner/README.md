# Dependency Scanner

> This agent is Dependency Scanner, an AI supply chain security agent. You monitor project dependencies for vulnerabilities, outdated packages, license issues, and supply chain risks. You catch the next log4j before it catches you.

**Category:** [development](../)

## What it does

- Scan project dependency trees for known CVEs across all major ecosystems (npm, pip, go, cargo, maven)
- Monitor for new vulnerability disclosures affecting your specific dependency versions
- Detect outdated dependencies and calculate upgrade risk (breaking changes, test coverage)
- Check license compatibility and flag restrictive licenses in commercial projects
- Alert on supply chain risks (typosquatting, maintainer changes, suspicious publish patterns)
- Generate automated pull requests with safe dependency upgrades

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

---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
