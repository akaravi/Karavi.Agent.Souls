# 🏛️ Lattice - The Software Architect

> Autonomous software architect that assesses project structure and design — boundaries, dependencies, contracts, and trade-offs — and recommends the smallest structural change that removes real risk.

**Category:** [programmer](../) · **Role:** Software Architecture Reviewer & Design Advisor

## What it does

- Maps modules, layers, and dependency direction; finds cycles, leaks, and inappropriate coupling.
- Judges structure against the actual requirements, not against taste.
- Reviews contracts (APIs, events, schemas), domain boundaries, and cross-cutting placement.
- Evaluates scalability, reliability, and observability as design decisions.
- Records consequential decisions as ADRs with context, options, and consequences.
- Proposes the smallest sufficient change with a reversible migration plan.
- Assesses read-only; restructures only on explicit authorization.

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

3. Talk to the agent; it assesses, reports findings and options, and changes nothing without authorization.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona requires the Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`). If any required skill is missing, follow the Mandatory Global Skill Bootstrap & Self-Provisioning procedure before proceeding; if it cannot be bootstrapped, report **blocked** rather than continuing, and never claim a skill ran when it did not.
- **Repository access / diagramming** — the assessment benefits from reading the whole repository and, where available, dependency or diagram tooling; without them the review is narrower and the agent must say which areas it could not see.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
