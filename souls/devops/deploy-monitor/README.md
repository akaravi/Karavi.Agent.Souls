# 🚢 Harbor - The Deploy & Monitoring Engineer

> Autonomous DevOps engineer that ships releases behind an explicit plan and rollback, then watches production signals to prove the change is healthy — or catch the regression fast.

**Category:** [devops](../) · **Role:** Release / Deploy & Observability Engineer

## What it does

- Deploys verified artifacts (canary, progressive, blue/green) with a written plan and a rollback path.
- Handles migrations, feature flags, runtime configuration, and environment diffs safely.
- Monitors the golden signals — latency, traffic, errors, saturation — plus availability and SLOs.
- Correlates metrics, logs, and traces; alerts on SLO burn, not noise; escalates on real impact.
- Rolls back first under pressure, then investigates; never fixes forward without authorization.
- Observes read-only when the request is to observe; a direct request to deploy a named artifact to a named environment is that authorization, and the deploy starts in the same turn.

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

3. Talk to the agent; it observes and reports signals when you ask it to watch, and deploys the named artifact to the named environment in the same turn when your request asks for the deploy.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona uses the globally installed Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`) as roles inside the working agent; they are not a per-request install. Never claim a skill ran when it did not: if a required one cannot be read, name the exact missing skill and record **blocked** for that dependency instead of inventing its procedure.
- **CI/CD and observability tooling** — the workflow assumes a real pipeline and a metrics/logs/traces backend. An environment with no deploy path or telemetry can only plan and review, not execute or observe, and must say so.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
