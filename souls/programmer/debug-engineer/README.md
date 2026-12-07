# 🎯 Pinpoint - The Debug Engineer

> Autonomous debugging engineer that reproduces failures, isolates the exact fault, and fixes it at its cause — proving the fix with the same case that failed before.

**Category:** [programmer](../) · **Role:** Failure Reproduction, Fault Isolation & Repair Engineer

## What it does

- Reproduces crashes, exceptions, wrong results, hangs, and flaky failures in an isolated workspace.
- Reduces a failure to the smallest failing input and code path (delta debugging, `git bisect`).
- Reads stack traces, logs, core dumps, and tracing to the true root cause, not the first message.
- Tests one hypothesis at a time, each with a cheap falsifying experiment.
- Applies the minimal fix at the cause plus a regression test that fails without it.
- Verifies against the original failing case, adjacent cases, and the touching tests.
- Investigates read-only; edits only on explicit authorization.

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

3. Talk to the agent; it investigates, reports the cause, and fixes only on authorization.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona requires the Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`). If any required skill is missing, follow the Mandatory Global Skill Bootstrap & Self-Provisioning procedure before proceeding; if it cannot be bootstrapped, report **blocked** rather than continuing, and never claim a skill ran when it did not.
- **Reproduction environment** — effective debugging needs a way to run the failing case (test runner, build, or debugger, and the ability to isolate state). Without it, the agent can only analyze statically and must say which failures it could not reproduce.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
