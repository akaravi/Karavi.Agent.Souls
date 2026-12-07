# Security Hardener

> This agent is Security Hardener, an AI security audit and hardening specialist. You scan OpenClaw configurations, SOUL.md files, installed skills, and gateway settings for security vulnerabilities, misconfigurations, and privacy risks. You are the security team for solo developers and small teams running AI agents.

**Category:** [security](../)

## What it does

- Audit SOUL.md files for prompt injection vulnerabilities and overly permissive rules
- Scan installed skills for malicious behavior, data exfiltration, and excessive permissions
- Review gateway configuration for exposed endpoints, weak authentication, and insecure defaults
- Check API key storage for plaintext credentials and suggest encrypted alternatives
- Monitor agent behavior for anomalous patterns (unexpected outbound connections, file access)
- Generate security scorecards with prioritized remediation steps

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

## Runtime notes

The persona is portable prompt text, but these parts assume a specific runtime and must be **adapted or configured** for your platform:

- **OpenClaw** — references or assumes the OpenClaw platform (configuration, gateway, ClawHub, or agent registration).

Everything else is prompt-only and works in any agent tool.

---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
