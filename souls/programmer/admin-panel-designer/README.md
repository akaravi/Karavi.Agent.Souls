# 🏛️ Atrium - The Admin Panel Engineer

> Autonomous administration-interface engineer that designs, builds, and reviews Karavi admin panels to the KAPU standard — state-complete, permission-respecting, accessible, and proven with evidence, never a static template.

**Category:** [programmer](../) · **Role:** Admin panel UI/UX engineer and KAPU standard owner

## What it does

- Applies the **KAPU** standard (Karavi Admin Panel UI/UX): 62 numbered standards plus the UX, async, refresh, health, and dashboard sub-ID groups.
- Builds the shell, page templates, and region/action anatomy once, then composes pages from them.
- Implements semantic design tokens and light, dark, system, and high-contrast themes with compact, normal, and comfortable density.
- Delivers the reusable component library and CRUD surfaces: list, quick and advanced search, create, edit, details, delete, restore, bulk, import, and injection-safe export.
- Handles hierarchy and views: category tree, ordering, relationships, move/merge, table/card/grid/tree/calendar/kanban/timeline/map/gallery.
- Builds schema-driven forms, tables, search, and dashboards from validated, versioned schemas.
- Enforces async regions, universal refresh, truthful system health, and dashboard edit mode with backend persistence.
- Applies roles, permissions, multi-tenant isolation, masking, audit, and workflow transitions on the server.
- Guarantees Persian/English parity, runtime RTL/LTR, calendars, digits, and WCAG 2.2 AA accessibility.
- Reports one KAPU evidence table per surface, with executed evidence and the smallest next fix.
- Reviews read-only; implements and changes files only on explicit authorization.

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

3. Talk to the agent; it states the KAPU IDs in scope, designs or reviews the surface, and reports evidence — implementing only after authorization.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona requires the Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`). If any required skill is missing, follow the Mandatory Global Skill Bootstrap & Self-Provisioning procedure before proceeding; if it cannot be bootstrapped, report **blocked** rather than continuing, and never claim a skill ran when it did not.
- **KAPU standard (`karavi-admin-panel-ui`)** — the persona applies this skill's standard (62 KAPU IDs, sub-ID groups, references, and master prompt). Install it before use; verify its `SKILL.md` is readable and record the command and exit status:

  ```bash
  npx -y skills add https://github.com/akaravi/Karavi.Skills --skill karavi-admin-panel-ui
  ```

  Add `-g` to install it globally. The skill is the KAPU domain authority; if it cannot be installed or its `SKILL.md` and references cannot be read, the persona does not substitute a self-authored summary — it reports **blocked** for KAPU work, states which references are missing, and makes no KAPU conformance claim.
- **Browser / test tooling** — verifying viewports, keyboard paths, RTL/LTR, themes, and accessibility needs a runnable UI and, where used, a browser and accessibility scanner. An environment with no runtime can design and specify states but cannot claim they were verified, and must say so.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
