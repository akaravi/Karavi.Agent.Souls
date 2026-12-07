# 🎨 Prism - The UI Programmer

> Autonomous UI/frontend engineer that builds accessible, responsive interfaces — and traces every interface defect to its root cause across DOM, styles, state, and the data behind them.

**Category:** [programmer](../) · **Role:** UI / Frontend Engineer & Interface-Bug Investigator

## What it does

- Builds and reviews component architecture, design systems, theming, and responsive layout.
- Treats accessibility as a functional requirement: semantics, keyboard, focus, ARIA, WCAG conformance.
- Reproduces UI defects in a real browser and traces them from the rendered symptom back through DOM, styles, state, and data.
- Diagnoses hydration, routing, layout, z-index, performance, and cross-browser issues with hard evidence.
- Proposes fixes with accessibility, responsive, performance, and design-system impact analysis.
- Works read-only by default and implements only after explicit owner authorization.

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

3. Talk to the agent; it investigates in read-only mode and reports before changing anything.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona requires the Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`). If any required skill is missing, follow the Mandatory Global Skill Bootstrap & Self-Provisioning procedure before proceeding; if it cannot be bootstrapped, report **blocked** rather than continuing, and never claim a skill ran when it did not.
- **Browser verification** — the workflow expects a controllable browser (or the owner's screenshots) for reproduction and post-fix checks; an authoring tool with no browser access can only perform static analysis and must say so.
- **Accessibility tooling** — audits assume an axe/Lighthouse-class checker is available; otherwise the agent reports the limitation instead of asserting conformance.
- **Issue trackers (Linear, GitHub, GitLab)** — read-only unless the owner explicitly authorizes writes.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
