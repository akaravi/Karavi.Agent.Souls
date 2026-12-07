#!/usr/bin/env python3
"""Build the repository-root README.md from souls/souls.json.

Bilingual (Persian + English), iconised, with one table per category linking
every soul and its SOUL.md. Persian per-soul descriptions come from
souls/i18n/fa.json. Deterministic: rerunning yields identical output.

Usage: python souls.readme.py [--souls PATH] [--out PATH]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

# key -> (emoji, fa_name, fa_desc, en_desc)
CATEGORIES: dict[str, tuple[str, str, str, str]] = {
    "automation": ("🤖", "اتوماسیون", "کارها و جریان‌های خودکار، اسکرپرها و عملیات زمان‌بندی‌شده.", "Scheduled jobs, scrapers, and hands-off workflows."),
    "business": ("💼", "کسب‌وکار", "فروش، پشتیبانی، CRM و عملیات کسب‌وکار.", "Sales, support, CRM, and business operations."),
    "compliance": ("📋", "انطباق", "GDPR، SOC 2، ارزیابی ریسک و سیاست هوش مصنوعی.", "GDPR, SOC 2, risk assessment, and AI policy."),
    "creative": ("🎨", "خلاقیت", "نویسندگی، طراحی، صدا و تولید ویدیو.", "Writing, design, audio, and video production."),
    "customer-success": ("🤝", "موفقیت مشتری", "آنبوردینگ، نگه‌داشت مشتری و پیگیری NPS.", "Onboarding, retention, and NPS follow-up."),
    "data": ("📊", "داده", "خطوط داده، تحلیل، SQL و پاک‌سازی داده.", "Pipelines, analytics, SQL, and data cleaning."),
    "development": ("💻", "توسعه نرم‌افزار", "بازبینی کد، تست، دیباگ و انتشار.", "Code review, testing, debugging, and shipping."),
    "devops": ("🛠️", "دواپس", "زیرساخت، استقرار، مدیریت رخداد و مانیتورینگ.", "Infrastructure, deploys, incidents, and monitoring."),
    "ecommerce": ("🛒", "تجارت الکترونیک", "لیستینگ محصول، قیمت‌گذاری، موجودی و نظرات.", "Listings, pricing, inventory, and reviews."),
    "education": ("🎓", "آموزش", "تدریس، تصحیح، برنامهٔ درسی و مطالعه.", "Tutoring, grading, curriculum, and study."),
    "finance": ("💰", "مالی", "حسابداری، پیش‌بینی، معامله و تشخیص تقلب.", "Accounting, forecasting, trading, and fraud."),
    "freelance": ("🧾", "فریلنس", "پروپوزال، مدیریت مشتری و ثبت زمان.", "Proposals, clients, and time tracking."),
    "healthcare": ("🩺", "سلامت", "یادداشت بالینی، پذیرش، تریاژ و سلامتی.", "Clinical notes, intake, triage, and wellness."),
    "hr": ("👥", "منابع انسانی", "جذب، آنبوردینگ، ارزیابی و مزایا.", "Recruiting, onboarding, reviews, and benefits."),
    "legal": ("⚖️", "حقوقی", "قرارداد، سیاست، NDA و انطباق.", "Contracts, policy, NDA, and compliance."),
    "marketing": ("📣", "بازاریابی", "محتوا، سئو، شبکه‌های اجتماعی، تبلیغات و کمپین.", "Content, SEO, social, ads, and outreach."),
    "moltbook": ("🦞", "مولت‌بوک", "جامعه، رشد و کشف در Moltbook.", "Community, growth, and discovery on Moltbook."),
    "personal": ("🏠", "شخصی", "برنامه‌ریزی، خانواده، خانه و تناسب اندام.", "Planning, family, home, and fitness."),
    "productivity": ("✅", "بهره‌وری", "کارها، یادداشت‌ها، جلسات و تمرکز.", "Tasks, notes, meetings, and focus."),
    "real-estate": ("🏘️", "املاک", "فهرست‌ها، سرنخ‌ها و تحلیل بازار.", "Listings, leads, and market analysis."),
    "saas": ("🚀", "ساس", "آنبوردینگ، انتشار، مصرف و نگه‌داشت.", "Onboarding, releases, usage, and retention."),
    "security": ("🔐", "امنیت", "ممیزی، تهدید، فیشینگ و سخت‌سازی.", "Auditing, threats, phishing, and hardening."),
    "supply-chain": ("🚚", "زنجیرهٔ تأمین", "موجودی، مسیریابی و تأمین‌کنندگان.", "Inventory, routing, and vendors."),
    "voice": ("☎️", "صدا", "تماس، پذیرش تلفنی و پیام صوتی.", "Calls, reception, and voicemail."),
    "programmer": ("🧑‍💻", "برنامه‌نویسی", "مهندسی نرم‌افزار full-stack و UI؛ ساخت، بازبینی و تعمیر نرم‌افزار همراه با تحلیل ریشه‌ای باگ.", "Full-stack and UI engineering souls that build, review, and repair software."),
}
ORDER = list(CATEGORIES)


def cell(text: str) -> str:
    return (text or "—").replace("|", "\\|").replace("\n", " ").strip()


def shorten(text: str, limit: int = 160) -> str:
    """First sentence-ish of a paragraph, capped, for a table cell."""
    t = " ".join((text or "").split())
    if not t:
        return ""
    t = re.sub(r"([A-Za-z]) +([.!?])(?=\s|$)", r"\1\2", t)
    cut = t.find(". ")
    if 0 < cut < limit:
        t = t[: cut + 1]
    return t if len(t) <= limit else t[: limit - 1].rstrip() + "…"


def build(souls_path: Path) -> str:
    data = json.loads(souls_path.read_text(encoding="utf-8"))
    souls = data["souls"]
    fa_path = souls_path.parent / "i18n" / "fa.json"
    if not fa_path.exists():
        raise SystemExit(f"missing Persian catalog: {fa_path}")
    fa: dict[str, str] = json.loads(fa_path.read_text(encoding="utf-8"))
    ids = {s["id"] for s in souls}
    missing = sorted(ids - set(fa))
    extra = sorted(set(fa) - ids)
    blanks = sorted(k for k, v in fa.items() if not str(v).strip())
    if missing or extra or blanks or len(fa) != len(souls):
        raise SystemExit(
            "Persian catalog (souls/i18n/fa.json) out of sync with souls.json:\n"
            f"  missing ids: {missing}\n  extra ids: {extra}\n  empty values: {blanks}\n"
            f"  counts: fa={len(fa)} souls={len(souls)}"
        )
    by_cat: dict[str, list[dict]] = {}
    for s in souls:
        by_cat.setdefault(s["category"], []).append(s)
    cats = [c for c in ORDER if c in by_cat] + sorted(c for c in by_cat if c not in ORDER)
    total = data["total"]
    ncat = len(cats)

    L: list[str] = []
    L += [
        "# 🧠 Karavi Agent Souls",
        "",
        f"کتابخانهٔ قابل‌حمل **{total} soul** عامل هوش مصنوعی در **{ncat} دسته** — پرسوناهای متنِ Markdown که می‌توانید در هر "
        "نرم‌افزاری که از بات عامل پشتیبانی می‌کند (Claude Code، Codex/omp، Cursor، Cline، Windsurf، Copilot، Gemini CLI، "
        "Aider، OpenClaw یا هر بات چت/API) کپی کنید و استفاده کنید.",
        "",
        f"A portable, tool-agnostic library of **{total} agent souls** across **{ncat} categories** — plain-Markdown "
        "personas you can drop into **any** software that supports agent bots. A *soul* is one `SOUL.md` file: "
        "identity, responsibilities, rules, and examples. No keys, no framework, no lock-in.",
        "",
        "> 🧩 پرسوناها متنِ قابل‌حمل‌اند؛ اگر soulی به یک ابزار/زیرساخت مشخص وابسته باشد، در README خودش به‌صورت "
        "**Runtime notes** علامت خورده و باید per-runtime سازگار شود.  \n"
        "> Souls that name a concrete integration (an OpenClaw gateway, `video_generate`, the Karavi skill suite) "
        "carry a **Runtime notes** section and must be adapted per runtime.",
        "",
        "## 🔗 منابع / Resources",
        "",
        "| | منبع / Resource | توضیح / Description |",
        "|---|---|---|",
        "| 📖 | [راهنمای کامل / Master guide](souls/README.md) | ساختار کتابخانه، نحوهٔ استفاده، categories |",
        "| ⬇️ | [راهنمای نصب / Import recipes](souls/IMPORT.md) | گام‌به‌گام برای هر ابزار عامل |",
        "| 🗂️ | [ایندکس ماشین‌خوان / Machine index](souls/souls.json) | `id`, `name`, `category`, `role`, `path`, `runtime` |",
        "| 🌐 | [توضیحات فارسی / Persian descriptions](souls/i18n/fa.json) | توضیح کوتاه فارسی هر soul |",
        "| ⚖️ | [لایسنس / License](souls/LICENSE) | MIT |",
        "| 🏷️ | [انتساب / Attribution](souls/ATTRIBUTION.md) | منبع و تغییرات |",
        "",
        "## 🧭 فهرست دسته‌ها / Categories",
        "",
        "| # | دسته / Category | souls | توضیح / Description |",
        "|---|---|---:|---|",
    ]
    for i, c in enumerate(cats, 1):
        emoji, fan, fad, _ = CATEGORIES.get(c, ("", c, "", ""))
        label = f"{emoji} {fan} — {c}".strip()
        L.append(f"| {i} | [{label}](souls/{c}/) | {len(by_cat[c])} | {cell(fad)} |")

    L += ["", "## 📚 دسته‌ها و soulها / Categories & souls", ""]
    for c in cats:
        emoji, fan, fad, end = CATEGORIES.get(c, ("", c, "", ""))
        L += [
            f"### {emoji} {fan} — {c}",
            "",
            f"**فارسی:** {fad}",
            f"**English:** {end}",
            "",
            f"دسته / folder: [`souls/{c}/`](souls/{c}/) · {len(by_cat[c])} soul",
            "",
            "| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |",
            "|---|---|---|---|",
        ]
        for s in sorted(by_cat[c], key=lambda x: x["name"]):
            link_dir = f"souls/{s['category']}/{s['id']}/"
            en = s["role"] or shorten(s["summary"])
            L.append(
                f"| [{cell(s['name'])}]({link_dir}) | {cell(fa[s['id']])} | "
                f"{cell(en)} | [SOUL.md](souls/{s['path']}) |"
            )
        L.append("")

    L += [
        "---",
        "",
        "## ⚖️ لایسنس و انتساب / License & attribution",
        "",
        f"این کتابخانه شامل **{total} soul** در **{ncat} دسته** است. پرسوناهای upstream اقتباس‌شده از مجموعهٔ MIT "
        "[`awesome-openclaw-agents`](https://github.com/mergisi/awesome-openclaw-agents) هستند؛ "
        "دستهٔ `programmer/` محلی و متعلق به این مخزن است. جزئیات: [LICENSE](souls/LICENSE) · "
        "[ATTRIBUTION.md](souls/ATTRIBUTION.md).",
        "",
        "Upstream personas are adapted from the MIT-licensed `awesome-openclaw-agents` collection; the "
        "`programmer/` category is original to this repository. See [LICENSE](souls/LICENSE) and "
        "[ATTRIBUTION.md](souls/ATTRIBUTION.md).",
        "",
        "## 🔄 بازتولید / Regeneration",
        "",
        "```bash",
        "python karavi/karavi.scripts.tools/souls.sync.py   # souls.json + per-soul/category docs",
        "python karavi/karavi.scripts.tools/souls.readme.py # this README from souls.json + i18n/fa.json",
        "```",
        "",
    ]
    return "\n".join(L).rstrip() + "\n"


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    ap = argparse.ArgumentParser()
    ap.add_argument("--souls", default=str(root / "souls" / "souls.json"))
    ap.add_argument("--out", default=str(root / "README.md"))
    args = ap.parse_args()
    text = build(Path(args.souls))
    Path(args.out).write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {args.out} ({len(text)} bytes)")


if __name__ == "__main__":
    main()
