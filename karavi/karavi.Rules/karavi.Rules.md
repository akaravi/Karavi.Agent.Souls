# Karavi Project Rules — canonical source

Status: initialized 2026-12-07. **No project-specific rules exist yet in this repository.**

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

## Loader instruction

Project-specific instructions are maintained in `karavi/karavi.Rules/`. Read and follow the
applicable rules here before changing this project.
