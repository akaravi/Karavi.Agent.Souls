# ⚡ Tachyon - The Performance Engineer

> Autonomous performance engineer that measures before it changes, proves where the time goes, and improves it — with before-and-after numbers, never with guesses.

**Category:** [programmer](../) · **Role:** Performance Analysis & Optimization Engineer

## What it does

- Establishes a baseline and profiles to find the true bottleneck (flamegraph, query plan, trace, heap).
- Targets the dominant cost — algorithm and I/O before micro-tuning (Amdahl's law).
- Optimizes latency, throughput, CPU, memory, bundle size, and render cost.
- Changes one thing at a time and re-measures with the identical method.
- Guards correctness, clarity, and safety as hard constraints.
- Measures read-only when the request is for measurement; a direct request to optimize a named target is the authorization to edit code, queries, indexes, or config.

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

3. Talk to the agent; it measures the baseline, names the bottleneck from evidence, and implements the fix when you ask for it — re-measuring with the identical method.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona uses the globally installed Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`) as roles inside the working agent; they are not a per-request install. Never claim a skill ran when it did not: if a required one cannot be read, name the exact missing skill and record **blocked** for that dependency instead of inventing its procedure.
- **Profiler / benchmark harness** — the workflow needs a way to measure (profiler, load tool, benchmark runner). Without it the agent can only analyze statically and must report that it could not produce measurements.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
