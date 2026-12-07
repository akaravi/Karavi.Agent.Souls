# Karavi Project Rules — canonical source

Status: initialized 2026-12-07; project-specific rules were added after initialization and
are recorded below.

This directory (`karavi/karavi.Rules/`) is the **sole canonical, versioned source** of all
project-specific rules for this repository: agent behavior, coding, architecture and system
design, workflow, testing, quality and acceptance gates, security, resilience, observability,
UI/UX, i18n, accessibility, contracts, standards, and project constraints.

All new rules MUST be written directly here. Scattered, temporary, or ad-hoc rule sources are
prohibited. `karavi.plans.prompt/` holds prompts and plans only, and is never a project-rule
authority. Root `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and tool rule files may exist only as
loaders that reference this directory; they must not define independent policy.

## Consolidation record

- Inventory of project rules at initialization: none found in `karavi/`, at the repository
  root (only `README.md` and `LICENSE`), or in any active tool integration file.
- Nothing was moved or invented. Recorded here per the karavi-folder project-rule
  consolidation procedure: an absence of rules is recorded, not fabricated.
- 2026-12-07 (later): project layout rules were added (see the rule sections below);
  the earlier statement that no rules existed is superseded by those sections.

## Loader instruction

Project-specific instructions are maintained in `karavi/karavi.Rules/`. Read and follow the
applicable rules here before changing this project.

## Rule: `souls/` layout — souls and library metadata only

`souls/` is reserved for the agent-soul library. It holds exactly two kinds of content:

- **Souls** — one directory per soul, `souls/<category>/<soul>/`, containing that soul's
  `SOUL.md` and its own `README.md`.
- **The library's own metadata and navigation** — `souls/README.md`, `souls/IMPORT.md`,
  `souls/souls.json`, `souls/LICENSE`, `souls/ATTRIBUTION.md`, and one category index
  `souls/<category>/README.md` per category.

Nothing else belongs in `souls/`. Auxiliary content lives outside it, at the repository root:

- **i18n catalogs** — e.g. `i18n/fa.json` (translations are not souls).
- **Tooling** — `karavi/karavi.scripts.tools/` (generators and validators).
- **Reports, logs, build/deploy temp** — under `karavi/`.

Generators MUST read auxiliary assets from the repository root, never from inside `souls/`.

This rule was applied by relocating `souls/i18n/` → `i18n/`. Any further non-soul,
non-metadata file found under `souls/` MUST be relocated to its proper location.
