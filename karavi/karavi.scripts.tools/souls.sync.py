#!/usr/bin/env python3
"""Sync the open-source "awesome-openclaw-agents" soul collection into this
repository's portable `souls/` library.

For every category/soul it:
  * copies SOUL.md and neutralises the "powered by OpenClaw" coupling so the
    persona works in any agent-bot runtime;
  * writes a uniform, tool-agnostic README.md with universal import steps;
  * preserves the human-facing prose (Overview / Use Cases / Example Outputs /
    Tips) from the source README, dropping provider-specific install sections.

Also emits souls.json (machine-readable index) and one README.md per category.

Usage: python souls.sync.py [--src PATH] [--dst PATH]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

CATEGORY_META = {
    "automation": ("🤖", "Scheduled jobs, scrapers, and hands-off workflows."),
    "business": ("💼", "Sales, support, CRM, and business operations."),
    "compliance": ("📋", "GDPR, SOC 2, risk assessment, and AI policy."),
    "creative": ("🎨", "Writing, design, audio, and video production."),
    "customer-success": ("🤝", "Onboarding, retention, and NPS follow-up."),
    "data": ("📊", "Pipelines, analytics, SQL, and data cleaning."),
    "development": ("💻", "Code review, testing, debugging, and shipping."),
    "devops": ("🛠️", "Infrastructure, deploys, incidents, and monitoring."),
    "ecommerce": ("🛒", "Listings, pricing, inventory, and reviews."),
    "education": ("🎓", "Tutoring, grading, curriculum, and study."),
    "finance": ("💰", "Accounting, forecasting, trading, and fraud."),
    "freelance": ("🧾", "Proposals, clients, and time tracking."),
    "healthcare": ("🩺", "Clinical notes, intake, triage, and wellness."),
    "hr": ("👥", "Recruiting, onboarding, reviews, and benefits."),
    "legal": ("⚖️", "Contracts, policy, NDA, and compliance."),
    "marketing": ("📣", "Content, SEO, social, ads, and outreach."),
    "moltbook": ("🦞", "Community, growth, and discovery on Moltbook."),
    "personal": ("🏠", "Planning, family, home, and fitness."),
    "productivity": ("✅", "Tasks, notes, meetings, and focus."),
    "real-estate": ("🏘️", "Listings, leads, and market analysis."),
    "saas": ("🚀", "Onboarding, releases, usage, and retention."),
    "security": ("🔐", "Auditing, threats, phishing, and hardening."),
    "supply-chain": ("🚚", "Inventory, routing, and vendors."),
    "voice": ("☎️", "Calls, reception, and voicemail."),
    "programmer": ("🧑‍💻", "Software engineering souls that build, review, repair, and test code."),
}

EMOJI_RE = re.compile(r"^[\s#]*((?:[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200d]+)\s*)")
SHORTCODE_RE = re.compile(r"^:([a-z0-9_+\-]+):\s*")
SHORTCODES = {
    "dart": "🎯", "chart_with_upwards_trend": "📈", "briefcase": "💼", "airplane": "✈️",
    "zap": "⚡", "writing_hand": "✍️", "wrench": "🔧", "video_game": "🎮",
    "telephone_receiver": "📞", "sunrise": "🌅", "studio_microphone": "🎙️",
    "speech_balloon": "💬", "shopping_cart": "🛒", "shield": "🛡️", "rotating_light": "🚨",
    "red_circle": "🔴", "recycle": "♻️", "pencil2": "✏️", "package": "📦", "office": "🏢",
    "notebook": "📓", "newspaper": "📰", "movie_camera": "🎬", "mag": "🔍", "link": "🔗",
    "keyboard": "⌨️", "house": "🏠", "headphones": "🎧", "handshake": "🤝",
    "globe_with_meridians": "🌐", "gear": "⚙️", "email": "📧", "earth_americas": "🌎",
    "crescent_moon": "🌙", "clapper": "🎬", "building_construction": "🏗️", "books": "📚",
    "book": "📖", "bar_chart": "📊", "arrows_counterclockwise": "🔄",
}
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
KEEP_DETAIL_SECTIONS = {"overview", "use cases", "example outputs", "tips", "examples"}
DROP_LINE_RE = re.compile(r"(crewclaw|utm_|subscribe|badge\.svg|\.png\"|<p align|</p>|!\[)", re.I)

IMPORT_TABLE = """\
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
| **Any chat/API bot** | Paste `SOUL.md` as the system prompt |"""


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def split_title(text: str, trim: bool = True) -> tuple[str, str]:
    """Return (emoji, clean_title) from the first H1 of `text`."""
    for line in text.splitlines():
        m = HEADING_RE.match(line)
        if m and len(m.group(1)) == 1:
            raw = m.group(2).strip()
            emoji = ""
            em = EMOJI_RE.match("# " + raw)
            if em:
                emoji = em.group(1).strip()
                raw = raw[len(emoji):].strip()
            sc = SHORTCODE_RE.match(raw)
            if sc:
                emoji = emoji or SHORTCODES.get(sc.group(1), "")
                raw = raw[sc.end():].strip()
            raw = re.sub(r"^(Agent:|SOUL\.md\s*[—\-])\s*", "", raw).strip()
            if trim and " — " in raw:
                raw = raw.split(" — ", 1)[0].strip()
            elif trim and " - " in raw:
                left, right = raw.split(" - ", 1)
                if len(right.strip()) >= 20:
                    raw = left.strip()
            return emoji, raw
    return "", ""


def normalize_soul(text: str) -> str:
    text = re.sub(r"\s*powered by OpenClaw", "", text)
    # A removed suffix can leave "word ." / "word ,"; fix only sentence-final
    # punctuation preceded by a letter (never paths like `.env` or `.jpeg`).
    text = re.sub(r"([A-Za-z])[ \t]+([.!?])(?=\s|$)", r"\1\2", text)
    text = re.sub(r"([A-Za-z])[ \t]+,", r"\1,", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    return text.rstrip() + "\n"


def sections(text: str) -> list[tuple[str, list[str]]]:
    """Split markdown into H2 sections: list of (heading, body_lines)."""
    out: list[tuple[str, list[str]]] = []
    cur: list[str] | None = None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.*)$", line)
        if m:
            cur = []
            out.append((m.group(1).strip(), cur))
        elif cur is not None:
            cur.append(line)
    return out


def find_section(text: str, names: set[str]) -> list[str] | None:
    for heading, body in sections(text):
        if heading.lower() in names:
            return body
    return None


def first_paragraph(text: str) -> str:
    """First non-heading, non-list, non-frontmatter paragraph outside a code fence."""
    in_fence = False
    buf: list[str] = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not s:
            if buf:
                break
            continue
        if s.startswith("#") or s.startswith(">") or re.match(r"^\w+:\s", s):
            if buf:
                break
            continue
        buf.append(s)
    joined = " ".join(buf).strip()
    return re.sub(r"^You are\s+", "This agent is ", joined) if joined else ""


def bullets(lines: list[str], limit: int = 6) -> list[str]:
    out: list[str] = []
    for line in lines:
        s = line.strip()
        if re.match(r"^[-*]\s+", s):
            out.append(re.sub(r"^[-*]\s+", "", s).strip())
        if len(out) >= limit:
            break
    return out


def clean_details(readme_text: str) -> str:
    kept: list[tuple[str, list[str]]] = []
    for heading, body in sections(readme_text):
        if heading.lower() not in KEEP_DETAIL_SECTIONS:
            continue
        body = [l for l in body if not DROP_LINE_RE.search(l)]
        body = [re.sub(r"powered by OpenClaw", "powered by your agent runtime", l) for l in body]
        # trim leading/trailing blanks
        while body and not body[0].strip():
            body.pop(0)
        while body and not body[-1].strip():
            body.pop()
        if body:
            kept.append((heading, body))
    if not kept:
        return ""
    parts = ["## Details"]
    for heading, body in kept:
        parts.append("")
        parts.append(f"### {heading}")
        parts.extend(body)
    return "\n".join(parts).rstrip()


def category_readme(cat: str, souls: list[dict]) -> str:
    emoji, desc = CATEGORY_META.get(cat, ("", ""))
    lines = [f"# {emoji} {cat.replace('-', ' ').title()} souls".strip(), "", desc, ""]
    lines.append(f"{len(souls)} souls in this category.")
    lines.append("")
    lines.append("| Soul | Role |")
    lines.append("|---|---|")
    for s in sorted(souls, key=lambda x: x["id"]):
        role = s["role"] or s["summary"]
        lines.append(f"| [{s['title']}](./{s['id']}/) | {role} |")
    lines.append("")
    lines.append("Import steps: see [../IMPORT.md](../IMPORT.md).")
    return "\n".join(lines) + "\n"


def detect_runtime(text: str) -> list[tuple[str, str]]:
    """Return [(label, note)] for runtime-specific references in a persona."""
    notes: list[tuple[str, str]] = []
    if re.search(r"ClawHub", text) and not re.search(r"OpenClaw", text):
        notes.append(("ClawHub", "references ClawHub"))
    if re.search(r"OpenClaw", text):
        m = re.search(r"requires\s+OpenClaw\s+(v[\d.]+)", text)
        ver = f" (requires OpenClaw {m.group(1)}+)" if m else ""
        notes.append((
            f"OpenClaw{ver}",
            "references or assumes the OpenClaw platform (configuration, gateway, "
            "ClawHub, or agent registration)",
        ))
    if "video_generate" in text:
        notes.append((
            "`video_generate`",
            "expects a `video_generate` tool to produce video clips",
        ))
    if re.search(r"karavi-(prompt|rule|folder|council|judge|7expert)|Karavi Skill", text):
        notes.append((
            "Karavi skill suite",
            "uses the globally installed Karavi skills (`karavi-prompt`, `karavi-rule`, "
            "`karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`) as roles "
            "inside the working agent; they are not a per-request install — if a required "
            "one cannot be read, name the missing skill and record blocked",
        ))
    if "karavi-admin-panel-ui" in text:
        notes.append((
            "Karavi admin panel UI standard",
            "applies the `karavi-admin-panel-ui` skill (the KAPU standard) from the globally "
            "installed skill set (`~/.agents/skills/karavi-admin-panel-ui/SKILL.md`); it is "
            "never installed per request — if it is absent, record the UI surface as degraded "
            "and make no KAPU conformance claim",
        ))
    return notes


def role_from_soul(text: str) -> str:
    m = re.search(r"^\s*role:\s*\"?([^\"]+?)\"?\s*$", text, re.M)
    if m:
        return m.group(1).strip()
    m = re.search(r"\*\*Role:\*\*\s*(.+)", text)
    if m:
        return m.group(1).strip()
    return ""


def soul_readme(soul: dict, details: str) -> str:
    emoji = f"{soul['emoji']} " if soul["emoji"] else ""
    parts = [f"# {emoji}{soul['title']}", ""]
    if soul["summary"]:
        parts += [f"> {soul['summary']}", ""]
    meta = f"**Category:** [{soul['category']}](../)"
    if soul["role"]:
        meta += f" · **Role:** {soul['role']}"
    parts += [meta, ""]
    if soul["capabilities"]:
        parts += ["## What it does", ""]
        parts += [f"- {c}" for c in soul["capabilities"]]
        parts += [""]
    parts += [
        "## Use in any agent tool",
        "",
        "1. Copy [`SOUL.md`](./SOUL.md) — it is a plain-Markdown persona, no vendor lock-in.",
        "2. Drop it where your tool expects agent instructions:",
        "",
        IMPORT_TABLE,
        "",
        "3. Talk to the agent; it plays the role described in `SOUL.md`.",
        "",
        "See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).",
    ]
    runtime = soul.get("runtime") or []
    if runtime:
        parts += [
            "",
            "## Runtime notes",
            "",
            "The persona is portable prompt text, but these parts assume a specific "
            "runtime and must be **adapted or configured** for your platform:",
            "",
        ]
        for label, note in runtime:
            parts.append(f"- **{label}** — {note}.")
        parts += [
            "",
            "Everything else is prompt-only and works in any agent tool.",
        ]
    if details:
        parts += ["", details, ""]
    parts += [
        "",
        "---",
        "Adapted from the MIT-licensed `awesome-openclaw-agents` collection. "
        "See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).",
    ]
    return "\n".join(parts).rstrip() + "\n"


def json_role_for(agents_json: dict, category: str, soul_id: str) -> str:
    for e in agents_json["agents"]:
        if e.get("id") == soul_id and e.get("category") == category:
            return e.get("role", "") or ""
    return ""


def build(src: Path, dst: Path) -> dict:
    agents_dir = src / "agents"
    agents_json = json.loads(read_text(src / "agents.json"))
    index: list[dict] = []
    per_cat: dict[str, list[dict]] = {}

    for cat_dir in sorted(p for p in agents_dir.iterdir() if p.is_dir()):
        cat = cat_dir.name
        for soul_dir in sorted(p for p in cat_dir.iterdir() if p.is_dir()):
            sid = soul_dir.name
            soul_path = soul_dir / "SOUL.md"
            if not soul_path.exists():
                continue
            raw_soul = read_text(soul_path)
            soul_md = normalize_soul(raw_soul)

            src_readme = ""
            src_readme_path = soul_dir / "README.md"
            if src_readme_path.exists():
                src_readme = read_text(src_readme_path)

            if src_readme:
                emoji, title = split_title(src_readme)
            else:
                emoji, title = "", ""
            if not title:
                se, st = split_title(raw_soul)
                emoji, title = (emoji or se), (st or sid.replace("-", " ").title())

            summary = ""
            m = re.search(r"^>\s+(.*)$", src_readme, re.M)
            if m:
                summary = m.group(1).strip()
            if not summary:
                summary = first_paragraph(soul_md)
            summary = re.sub(r"powered by OpenClaw", "", summary).strip()

            caps = find_section(raw_soul, {"capabilities", "responsibilities"})
            capabilities = bullets(caps) if caps else []

            role = json_role_for(agents_json, cat, sid) or role_from_soul(raw_soul)

            soul = {
                "id": sid,
                "name": title,
                "title": title,
                "emoji": emoji,
                "category": cat,
                "role": role,
                "summary": summary,
                "capabilities": capabilities,
                "runtime": detect_runtime(soul_md),
                "path": f"{cat}/{sid}/SOUL.md",
            }

            write_text(dst / cat / sid / "SOUL.md", soul_md)
            write_text(dst / cat / sid / "README.md", soul_readme(soul, clean_details(src_readme)))
            index.append(soul)
            per_cat.setdefault(cat, []).append(soul)

    # Locally-authored souls (not from upstream): index and document the category,
    # but never overwrite their SOUL.md or hand-written README.md.
    known = {(s["category"], s["id"]) for s in index}
    for cat_dir in sorted(p for p in dst.iterdir() if p.is_dir()):
        for soul_dir in sorted(p for p in cat_dir.iterdir() if p.is_dir()):
            if (cat_dir.name, soul_dir.name) in known or not (soul_dir / "SOUL.md").exists():
                continue
            raw = read_text(soul_dir / "SOUL.md")
            emoji, title = split_title(raw, trim=False)
            caps = find_section(raw, {"capabilities", "responsibilities"})
            soul = {
                "id": soul_dir.name,
                "name": title or soul_dir.name.replace("-", " ").title(),
                "title": title or soul_dir.name.replace("-", " ").title(),
                "emoji": emoji,
                "category": cat_dir.name,
                "role": role_from_soul(raw),
                "summary": first_paragraph(raw),
                "capabilities": bullets(caps) if caps else [],
                "runtime": detect_runtime(raw),
                "path": f"{cat_dir.name}/{soul_dir.name}/SOUL.md",
            }
            index.append(soul)
            per_cat.setdefault(cat_dir.name, []).append(soul)

    for cat, souls in per_cat.items():
        write_text(dst / cat / "README.md", category_readme(cat, souls))

    public = [
        {k: s[k] for k in ("id", "name", "category", "role", "summary", "path", "runtime")}
        for s in sorted(index, key=lambda x: (x["category"], x["id"]))
    ]
    payload = {"total": len(public), "categories": len(per_cat), "souls": public}
    write_text(dst / "souls.json", json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    return payload


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="D:/DELETEEEEEEEEEE/awesome-openclaw-agents")
    ap.add_argument("--dst", default=str(Path(__file__).resolve().parents[2] / "souls"))
    args = ap.parse_args()
    payload = build(Path(args.src), Path(args.dst))
    print(f"Wrote {payload['total']} souls across {payload['categories']} categories -> {args.dst}")
    empty = [s["id"] for s in payload["souls"] if not s["summary"]]
    print(f"souls without summary: {len(empty)}", empty[:10])


if __name__ == "__main__":
    main()
