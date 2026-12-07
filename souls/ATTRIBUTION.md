# Attribution

The soul personas in this directory are **adapted from** the open-source
[`awesome-openclaw-agents`](https://github.com/mergisi/awesome-openclaw-agents)
collection, which is released under the MIT License (© 2025 OpenClaw Community).

## What was changed

- **Runtime-neutral personas, with flagged exceptions.** Every `SOUL.md` is upstream
  content with the "powered by OpenClaw" coupling removed from the identity line, so
  the *role and behavior* work in any agent-bot runtime. A minority of souls still
  name a concrete runtime integration — an OpenClaw gateway/ClawHub configuration, an
  `openclaw` CLI step, or a `video_generate` tool (some pinned to OpenClaw
  ≥ v2026.4.5). These are **real requirements of a specific runtime**, not incidental
  text: they are listed in `souls.json` under `runtime`, shown in each soul's README
  under **Runtime notes**, and must be adapted or configured per platform. The 22
  affected souls are enumerated in the master [README](./README.md#portability--runtime-notes).
- **Uniform, tool-agnostic docs.** Each soul gained a `README.md` with universal
  import steps (see [`IMPORT.md`](./IMPORT.md)); the upstream per-agent README's
  human-facing prose (Overview / Use Cases / Example Outputs / Tips) is preserved
  under a `Details` section, minus provider-specific install instructions.
- **Locally-authored souls.** The `programmer/` category
  (`full-stack-programmer`, `ui-programmer`, `code-implementer`, `security-reviewer`,
  `software-architect`, `qa-engineer`, `documentation-engineer`, `debug-engineer`,
  `performance-engineer`) and `devops/deploy-monitor` are original to this repository —
  not upstream — and add autonomous implementation/testing, security review, architecture
  assessment, quality assurance, documentation, debugging, performance optimization, and
  deploy/observability disciplines. They are not covered by the upstream MIT notice above;
  see the footer of each soul's README.
- **Consistent categories and index.** The 24 upstream categories are kept as-is
  (25 with the local `devops/deploy-monitor` joining the upstream `devops/` category).
  `souls.json` is rebuilt from the files
  on disk so it reflects reality: the upstream `agents.json` claimed 200 agents but
  5 were model-config bundles and several README links pointed at souls with no file.

## License

MIT. See [`LICENSE`](./LICENSE). This notice must be retained in copies and
substantial portions of the souls.
