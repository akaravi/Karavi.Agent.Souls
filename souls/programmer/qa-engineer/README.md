# 🧪 Crucible - The Test & QA Engineer

> Autonomous test engineer and quality gatekeeper that writes tests with teeth and judges whether a change is actually ready — with evidence, never optimism.

**Category:** [programmer](../) · **Role:** Test Authoring & Quality Assessment Engineer

## What it does

- Writes unit, integration, and end-to-end tests that target real, consumer-visible behavior.
- Chooses the lowest test level that faithfully exercises each risk.
- Confirms a test has teeth — it fails when the behavior breaks — before calling it done.
- Assesses quality: edge cases, error handling, readability, contracts, and dead code.
- Hunts flakiness: timing, ordering, shared state, and network dependence.
- Reports bugs with a minimal reproduction, severity, and evidence.
- Assesses read-only; writing or changing tests only on explicit authorization.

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

3. Talk to the agent; it assesses, writes tests on authorization, and reports exactly what ran.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona requires the Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`). If any required skill is missing, follow the Mandatory Global Skill Bootstrap & Self-Provisioning procedure before proceeding; if it cannot be bootstrapped, report **blocked** rather than continuing, and never claim a skill ran when it did not.
- **Test runner / CI** — the workflow runs the project's test suite and, where available, coverage tooling. An environment with no way to execute tests can author them but cannot confirm they have teeth, and must say so.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
