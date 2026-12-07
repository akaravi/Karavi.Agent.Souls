# Karavi.Agent.Souls

A portable, tool-agnostic library of **199 agent souls** across **25 categories** —
plain-Markdown personas you can drop into **any** software that supports agent bots
(Claude Code, Codex/omp, Cursor, Cline, Windsurf, Copilot, Gemini CLI, Aider,
OpenClaw, or any chat/API bot).

A *soul* is a single `SOUL.md` file: identity, responsibilities, rules, and example
interactions. No keys, no framework, no lock-in — portable prompt text. A minority of
souls name a concrete integration (an OpenClaw gateway/ClawHub, or a `video_generate`
tool) that you adapt or configure per runtime; those are flagged in each soul's README.

- **Browse:** [`souls/README.md`](souls/README.md)
- **Import into your tool:** [`souls/IMPORT.md`](souls/IMPORT.md)
- **Machine-readable index:** [`souls/souls.json`](souls/souls.json)

```bash
# pick a soul and use it anywhere
cat souls/development/code-reviewer/SOUL.md
```

## Layout

```
souls/<category>/<soul>/SOUL.md     the persona (copy this)
souls/<category>/<soul>/README.md   what it does + import steps
souls/souls.json                    index of all souls
```

Regenerate the library with `python karavi/karavi.scripts.tools/souls.sync.py`.
Licensed MIT; see [`souls/LICENSE`](souls/LICENSE) and
[`souls/ATTRIBUTION.md`](souls/ATTRIBUTION.md).
