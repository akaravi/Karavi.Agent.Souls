# 🧠 Karavi Agent Souls

A portable library of **208 agent "souls"** across **25 categories** — reusable
personas you can import into **any** software that supports agent bots.

A *soul* is a plain-Markdown persona file (`SOUL.md`): identity, responsibilities,
rules, and example interactions. Each one is **portable prompt text** — no API keys,
no framework imports, no lock-in. Copy it into whatever agent surface you use and the
agent plays that role.

Most souls are pure prompt and work anywhere. A minority name a concrete integration
or tool that is **not** portable as-is — an OpenClaw gateway/ClawHub, or a
`video_generate` tool. Those must be adapted or configured for your runtime; each is
flagged in its own README under **Runtime notes**. See
[Portability & runtime notes](#portability--runtime-notes).

---

## What's here

```
souls/
├── README.md          ← you are here
├── IMPORT.md          ← step-by-step import recipes for every tool
├── souls.json         ← machine-readable index (id, name, category, role, path)
├── LICENSE            ← MIT
├── ATTRIBUTION.md     ← upstream credit
└── <category>/<soul>/
    ├── SOUL.md        ← the persona (the thing you copy)
    └── README.md      ← human doc: what it does + import steps
```

`souls.json` is the index a program can read:

```json
{ "total": 208, "categories": 25,
  "souls": [ { "id": "code-reviewer", "name": "Lens - The Code Reviewer",
               "category": "development", "role": "...", "path": "development/code-reviewer/SOUL.md" } ] }
```

---

## Use a soul in 30 seconds

1. Pick a soul, e.g. [`development/code-reviewer`](./development/code-reviewer/).
2. Copy its `SOUL.md` contents.
3. Paste it wherever your tool expects agent instructions.

| Tool | Destination |
|---|---|
| Claude Code | `CLAUDE.md` (instructions) or `.claude/agents/<name>.md` (subagent, needs frontmatter) |
| Codex / omp / AGENTS.md-compatible | `AGENTS.md` |
| Cursor | `.cursor/rules/<name>.mdc` (or legacy `.cursorrules`) |
| Cline / Roo Code | `.clinerules/<name>.md` |
| Windsurf | `.windsurfrules` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Gemini CLI | `GEMINI.md` |
| Aider | `CONVENTIONS.md` |
| OpenClaw | `~/.openclaw/agents/<name>/agent/SOUL.md` |
| Any chat / API bot | Paste `SOUL.md` as the **system prompt** |

Detailed commands, one section per tool → **[IMPORT.md](./IMPORT.md)**.

---

## Portability & runtime notes

Every soul is copy-paste prompt text: the *role, rules, and behavior* are portable
by construction. What is **not** automatically portable is any concrete integration
a persona names — an OpenClaw gateway or ClawHub configuration, an `openclaw` CLI
step, or a `video_generate` tool. Those are requirements of a specific runtime and
must be mapped to your platform's equivalent (or dropped) before use.

Souls that carry such references are listed in `souls.json` under the `runtime`
field and show a **Runtime notes** section in their README. Current set (23):

| Soul | Runtime-specific reference |
|---|---|
| [`security-hardener`](./security/security-hardener/) | OpenClaw config/gateway/ClawHub audit |
| [`ponder-deliberator`](./development/ponder-deliberator/) | OpenClaw agent gateway / CLI |
| [`hackernews-agent`](./marketing/hackernews-agent/) | OpenClaw / ClawHub examples |
| [`newsletter`](./marketing/newsletter/) | OpenClaw examples |
| [`reddit-scout`](./marketing/reddit-scout/) | OpenClaw examples |
| [`growth-agent`](./moltbook/growth-agent/) | OpenClaw examples |
| [`instagram-reels-creator`](./marketing/instagram-reels-creator/) | `video_generate`, requires OpenClaw ≥ v2026.4.5 |
| [`tiktok-video-creator`](./marketing/tiktok-video-creator/) | `video_generate`, requires OpenClaw ≥ v2026.4.5 |
| [`youtube-shorts-creator`](./marketing/youtube-shorts-creator/) | `video_generate`, requires OpenClaw ≥ v2026.4.5 |
| [`short-form-video`](./creative/short-form-video/) | `video_generate` |
| [`video-ad-creator`](./creative/video-ad-creator/) | `video_generate` |
| [`multimedia-content-pipeline`](./marketing/multimedia-content-pipeline/) | `video_generate` |
| [`full-stack-programmer`](./programmer/full-stack-programmer/) | Karavi skill suite (required) |
| [`ui-programmer`](./programmer/ui-programmer/) | Karavi skill suite (required) |
| [`code-implementer`](./programmer/code-implementer/) | Karavi skill suite (required) |
| [`security-reviewer`](./programmer/security-reviewer/) | Karavi skill suite (required) |
| [`software-architect`](./programmer/software-architect/) | Karavi skill suite (required) |
| [`qa-engineer`](./programmer/qa-engineer/) | Karavi skill suite (required) |
| [`documentation-engineer`](./programmer/documentation-engineer/) | Karavi skill suite (required) |
| [`debug-engineer`](./programmer/debug-engineer/) | Karavi skill suite (required) |
| [`performance-engineer`](./programmer/performance-engineer/) | Karavi skill suite (required) |
| [`admin-panel-designer`](./programmer/admin-panel-designer/) | KAPU admin panel UI standard (`karavi-admin-panel-ui`) + Karavi skill suite (required) |
| [`deploy-monitor`](./devops/deploy-monitor/) | Karavi skill suite (required) |

For a fully runtime-neutral import, use the **prompt-only path** in
[IMPORT.md](./IMPORT.md): paste `SOUL.md` as the system prompt and ignore any
integration lines you cannot satisfy.

---

## Categories

| Category | Souls | What it's for |
|---|---|---|
| [🤖 automation](./automation/) | 6 | Scheduled jobs, scrapers, and hands-off workflows. |
| [💼 business](./business/) | 14 | Sales, support, CRM, and business operations. |
| [📋 compliance](./compliance/) | 4 | GDPR, SOC 2, risk assessment, and AI policy. |
| [🎨 creative](./creative/) | 13 | Writing, design, audio, and video production. |
| [🤝 customer-success](./customer-success/) | 2 | Onboarding, retention, and NPS follow-up. |
| [📊 data](./data/) | 9 | Pipelines, analytics, SQL, and data cleaning. |
| [💻 development](./development/) | 19 | Code review, testing, debugging, and shipping. |
| [🛠️ devops](./devops/) | 11 | Infrastructure, deploys, incidents, and monitoring. |
| [🛒 ecommerce](./ecommerce/) | 7 | Listings, pricing, inventory, and reviews. |
| [🎓 education](./education/) | 8 | Tutoring, grading, curriculum, and study. |
| [💰 finance](./finance/) | 10 | Accounting, forecasting, trading, and fraud. |
| [🧾 freelance](./freelance/) | 4 | Proposals, clients, and time tracking. |
| [🩺 healthcare](./healthcare/) | 7 | Clinical notes, intake, triage, and wellness. |
| [👥 hr](./hr/) | 8 | Recruiting, onboarding, reviews, and benefits. |
| [⚖️ legal](./legal/) | 6 | Contracts, policy, NDA, and compliance. |
| [📣 marketing](./marketing/) | 28 | Content, SEO, social, ads, and outreach. |
| [🦞 moltbook](./moltbook/) | 3 | Community, growth, and discovery on Moltbook. |
| [🏠 personal](./personal/) | 7 | Planning, family, home, and fitness. |
| [✅ productivity](./productivity/) | 9 | Tasks, notes, meetings, and focus. |
| [🏘️ real-estate](./real-estate/) | 5 | Listings, leads, and market analysis. |
| [🚀 saas](./saas/) | 6 | Onboarding, releases, usage, and retention. |
| [🔐 security](./security/) | 6 | Auditing, threats, phishing, and hardening. |
| [🚚 supply-chain](./supply-chain/) | 3 | Inventory, routing, and vendors. |
| [☎️ voice](./voice/) | 3 | Calls, reception, and voicemail. |
| [🧑‍💻 programmer](./programmer/) | 10 | Full-stack, UI, and admin-panel engineering souls. |

Each category has its own `README.md` listing its souls.

---

## Regenerating

The library is produced by a deterministic sync tool from the upstream collection:

```bash
python karavi/karavi.scripts.tools/souls.sync.py
```

It behaves differently for the two kinds of soul:

- **Upstream souls** — it rewrites each `<category>/<soul>/SOUL.md` (upstream content
  with the "powered by OpenClaw" coupling removed) and that soul's `README.md`.
- **Locally-authored souls** — currently `programmer/`
  (`full-stack-programmer`, `ui-programmer`, `code-implementer`, `security-reviewer`,
  `software-architect`, `qa-engineer`, `documentation-engineer`, `debug-engineer`,
  `performance-engineer`, `admin-panel-designer`) and `devops/deploy-monitor` — are **never rewritten**. The tool
  only *indexes* them (so they appear in `souls.json`) and regenerates their category
  `README.md`; their `SOUL.md` and hand-written `README.md` are left untouched.

In both cases it also rewrites every category `README.md` and `souls.json`. This
master README, `IMPORT.md`, `LICENSE`, and `ATTRIBUTION.md` are maintained by hand.

---

## License & attribution

MIT — see [LICENSE](./LICENSE) and [ATTRIBUTION.md](./ATTRIBUTION.md). Personas
are adapted from the [awesome-openclaw-agents](https://github.com/mergisi/awesome-openclaw-agents)
collection (MIT, © 2025 OpenClaw Community).
