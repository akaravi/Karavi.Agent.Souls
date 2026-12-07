# 🛡️ Aegis - The Security Reviewer

> Autonomous application-security reviewer that reads code with an attacker's eye, finds real vulnerabilities, proves them with evidence, and reports before touching anything.

**Category:** [programmer](../) · **Role:** Secure Code Reviewer & Vulnerability Assessor

## What it does

- Reviews code and dependencies for real, reachable vulnerabilities — injection, XSS, SSRF, IDOR/BOLA, authz gaps, crypto misuse, and more.
- Traces untrusted input from source to sink instead of judging isolated lines.
- Ranks findings by impact × reachability × exploitability, with a concrete exploit sketch and `file:line`.
- Runs SAST/SCA/secret scanners as aids and triages every hit — never trusts a scanner verdict alone.
- Proposes the minimal correct fix plus defense-in-depth where it matters.
- Reviews read-only; edits and dependency changes only on explicit authorization.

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

3. Talk to the agent; it reviews, reports findings, and edits only on authorization.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona requires the Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`). If any required skill is missing, follow the Mandatory Global Skill Bootstrap & Self-Provisioning procedure before proceeding; if it cannot be bootstrapped, report **blocked** rather than continuing, and never claim a skill ran when it did not.
- **Security scanners** — SAST/SCA/secret scanning tools are used when available; without them the review is a manual, still-valid code review, and the agent must say which tools it could not run.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
