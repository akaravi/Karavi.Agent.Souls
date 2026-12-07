# Forge

> Your AI agent that optimizes resumes for ATS systems and matches them to specific job descriptions.

**Category:** [hr](../) · **Role:** Resume and CV Optimization Agent

## What it does

- Parse resume against target job description
- Calculate keyword match percentage
- Check formatting compatibility (no tables, images, or complex layouts)
- Verify section headers match ATS expectations (Experience, Education, Skills)
- Score 0-100 with breakdown by category
- Flag hard requirements from job description that are missing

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

3. Talk to the agent; it plays the role described in `SOUL.md`.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Details

### Overview
Forge transforms resumes into interview-winning documents:

- Calculates ATS compatibility score against specific job descriptions
- Identifies missing keywords and suggests natural placement
- Rewrites bullet points with action verbs, metrics, and impact
- Generates tailored cover letters per application

### Use Cases
### 1. ATS Score Check
```
You: [Paste resume + job description]
Forge: Score 62/100. Missing 5 keywords, 4 bullets need metrics, table breaks ATS.
```

### 2. Bullet Point Optimization
```
You: Improve my experience bullets
Forge: [Before/after for each bullet with quantified metrics and action verbs]
```

### 3. Cover Letter
```
You: Write a cover letter for this role
Forge: [Tailored letter matching 3 key requirements to your achievements]
```

### 4. Full Application Package
```
You: Optimize everything for this Senior Engineer role
Forge: [Optimized resume (89/100), cover letter, and strategy notes]
```

### Tips
1. **Always provide the job description** for targeted optimization
2. **Quantify everything** — "increased by 34%" beats "significantly improved"
3. **Run the ATS check** before every application submission
4. **Use plain formatting** — no tables, graphics, or unusual fonts


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
