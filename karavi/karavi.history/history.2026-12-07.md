# 2026-12-07

## karavi/ workspace initialized
- Scaffolded the full 21-path canonical `karavi/` tree (helper scripts installed in
  `karavi/karavi.scripts.command/`), added bilingual folder guides, and wrote the
  `.gitignore` `# --- karavi ---` block.
- Recorded that no project-specific rules existed yet in `karavi/karavi.Rules/`.
- Fixed the installed `karavi-folder.init.ps1` helper: its `.gitignore` block now
  matches the documented four `karavi.temp.*` rules (no wildcard, no `!readme.md`
  negation) and its idempotency guard recognizes that block. Two reruns change
  neither file inventory nor content hashes.

## souls/ library imported
- Built a portable agent-soul library from the upstream `awesome-openclaw-agents`
  collection: **197 souls across 24 categories** under `souls/`.
- Each soul ships `SOUL.md` (runtime-neutral: "powered by OpenClaw" coupling
  removed) and a tool-agnostic `README.md` with universal import steps.
- Added `souls/README.md` (master guide + category index), `souls/IMPORT.md`
  (per-tool recipes), `souls/souls.json` (index), `souls/LICENSE`,
  `souls/ATTRIBUTION.md`, and one `README.md` per category.
- Corrected upstream inconsistencies: the index is rebuilt from the files on disk
  (197), so it no longer claims 200 agents, no longer counts 5 model-config
  bundles, and includes the two marketing souls missing from upstream JSON.
- Generator: `karavi/karavi.scripts.tools/souls.sync.py` (idempotent).
- Portability honesty pass: qualified the "works anywhere" claim across all docs.
  12 souls that name concrete runtime integrations (OpenClaw gateway/ClawHub,
  `video_generate`, some pinned to OpenClaw ≥ v2026.4.5) now carry a **Runtime
  notes** section in their README and a `runtime` field in `souls.json`; the master
  README, `IMPORT.md`, `ATTRIBUTION.md`, and root README state that integrations
  must be adapted/configured per runtime, with a prompt-only path as the neutral
  option. Also hardened `normalize_soul` against punctuation left by phrase removal.
- Added the locally-authored `souls/programmer/` category with two souls —
  `full-stack-programmer` (Atlas) and `ui-programmer` (Prism) — both carrying the
  autonomous bug-investigation and root-cause discipline attached by the owner,
  adapted per role (stack-wide vs browser/UI). Extended `souls.sync.py` to index and
  document locally-authored souls without overwriting them; library total is now 199
  souls across 25 categories.
- Added `karavi/karavi.scripts.tools/souls.readme.py`: generates the repository-root
  bilingual (Persian/English) `README.md` from `souls/souls.json` + `souls/i18n/fa.json`
  — iconised category index plus a per-category table with a Persian description, the
  English role, and links for all 199 souls and their `SOUL.md`. It hard-fails if the
  Persian catalog's id set differs from `souls.json` (missing/extra/empty) and falls
  back to the English summary where a soul has no role.
- Added a third locally-authored programmer soul, `souls/programmer/code-implementer`
  (Anvil) — implementation + test discipline: smallest correct change, tests that
  catch real regressions, run the cheapest covering checks before claiming done.
  Library is now 200 souls across 25 categories.
- Added `souls/devops/deploy-monitor` (Harbor) — release/deploy with a plan and
  rollback plus production monitoring (SLOs, golden signals, alerting); deploys
  only on explicit authorization. Aligned every per-soul Claude Code import row to
  note the `name`/`description` frontmatter requirement. Library is now 201 souls.
- Added `souls/programmer/security-reviewer` (Aegis) — secure code review and
  vulnerability assessment: source→sink tracing, severity by impact×reachability×
  exploitability, scanner triage, read-only until fix authorization. Library is now
  202 souls across 25 categories.
- Added `souls/programmer/software-architect` (Lattice) — structure/design review:
  dependency direction, coupling, contracts, ADRs, and reversible migration plans.
  Fixed the `REMEDIATED` status-enum typo in `security-reviewer`. Library is now 203
  souls across 25 categories.
- Added `souls/programmer/qa-engineer` (Crucible) — test authoring and quality
  assessment: tests with teeth (verified to fail when behavior breaks), risk-based
  leveling, flakiness hunting, and precise bug reports. Library is now 204 souls.
- Added `souls/programmer/documentation-engineer` (Quill) — code/project documentation:
  docs-as-code, runnable examples verified against source, and drift detection. Library
  is now 205 souls across 25 categories.
- Moved the Persian translation catalog `souls/i18n/` → repo-root `i18n/` so `souls/`
  holds souls only; `souls.readme.py` now reads `i18n/fa.json` from the repository root.
- Added a project rule (`karavi/karavi.Rules/karavi.Rules.md`): `souls/` contains souls
  and the library-level files only; auxiliary assets (i18n, tooling) live outside.
- Added `souls/programmer/debug-engineer` (Pinpoint) — reproduce → isolate → prove cause
  → minimal fix with a regression test, verified against the original failing case.
  Library is now 206 souls across 25 categories.
- Added `souls/programmer/performance-engineer` (Tachyon) — measure → find bottleneck →
  optimize with before/after numbers; correctness/safety as hard constraints. Library is
  now 207 souls across 25 categories.

## souls/programmer/admin-panel-designer added
- Added the locally-authored soul `admin-panel-designer` (Atrium) — admin panel
  UI/UX engineer that applies the KAPU standard, sourced from the
  `karavi-admin-panel-ui` skill (62 KAPU IDs + UX/async/refresh/health/dashboard
  sub-IDs, references, master prompt). Ships `SOUL.md` + hand-written `README.md`.
- Recorded the `karavi-admin-panel-ui` install command in the soul docs and, via
  `detect_runtime`, in `souls.json` `runtime`. Library is now 208 souls; the
  `programmer` category has 10.
- Updated the Persian catalog (`i18n/fa.json`), regenerated `souls.json`, the
  category READMEs, and the root bilingual `README.md`; refreshed stale counts in
  `souls/README.md` (199→208, devops 10→11, programmer 2→10, runtime set 22→23).
- Executed the documented install command
  `npx -y skills add https://github.com/akaravi/Karavi.Skills --skill karavi-admin-panel-ui`
  (exit 0). It targets the project-local `.agents/skills/` and creates `.claude/` +
  `skills-lock.json`; per the global-only Karavi skill policy those artifacts were
  removed and the canonical global copy at `~/.agents/skills/karavi-admin-panel-ui/`
  (readable `SKILL.md`, 18 references) is the verified entrypoint.
- Corrected the soul docs: the `karavi-admin-panel-ui` skill is the KAPU domain
  authority, so a missing/unreadable skill is a **blocked** KAPU work item, not a
  fallback to a self-authored summary.
