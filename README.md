# 🧠 Karavi Agent Souls

کتابخانهٔ قابل‌حمل **208 soul** عامل هوش مصنوعی در **25 دسته** — پرسوناهای متنِ Markdown که می‌توانید در هر نرم‌افزاری که از بات عامل پشتیبانی می‌کند (Claude Code، Codex/omp، Cursor، Cline، Windsurf، Copilot، Gemini CLI، Aider، OpenClaw یا هر بات چت/API) کپی کنید و استفاده کنید.

A portable, tool-agnostic library of **208 agent souls** across **25 categories** — plain-Markdown personas you can drop into **any** software that supports agent bots. A *soul* is one `SOUL.md` file: identity, responsibilities, rules, and examples. No keys, no framework, no lock-in.

> 🧩 پرسوناها متنِ قابل‌حمل‌اند؛ اگر soulی به یک ابزار/زیرساخت مشخص وابسته باشد، در README خودش به‌صورت **Runtime notes** علامت خورده و باید per-runtime سازگار شود.  
> Souls that name a concrete integration (an OpenClaw gateway, `video_generate`, the Karavi skill suite) carry a **Runtime notes** section and must be adapted per runtime.

## 🔗 منابع / Resources

| | منبع / Resource | توضیح / Description |
|---|---|---|
| 📖 | [راهنمای کامل / Master guide](souls/README.md) | ساختار کتابخانه، نحوهٔ استفاده، categories |
| ⬇️ | [راهنمای نصب / Import recipes](souls/IMPORT.md) | گام‌به‌گام برای هر ابزار عامل |
| 🗂️ | [ایندکس ماشین‌خوان / Machine index](souls/souls.json) | `id`, `name`, `category`, `role`, `path`, `runtime` |
| 🌐 | [توضیحات فارسی / Persian descriptions](i18n/fa.json) | توضیح کوتاه فارسی هر soul |
| ⚖️ | [لایسنس / License](souls/LICENSE) | MIT |
| 🏷️ | [انتساب / Attribution](souls/ATTRIBUTION.md) | منبع و تغییرات |

## 🧭 فهرست دسته‌ها / Categories

| # | دسته / Category | souls | توضیح / Description |
|---|---|---:|---|
| 1 | [🤖 اتوماسیون — automation](souls/automation/) | 6 | کارها و جریان‌های خودکار، اسکرپرها و عملیات زمان‌بندی‌شده. |
| 2 | [💼 کسب‌وکار — business](souls/business/) | 14 | فروش، پشتیبانی، CRM و عملیات کسب‌وکار. |
| 3 | [📋 انطباق — compliance](souls/compliance/) | 4 | GDPR، SOC 2، ارزیابی ریسک و سیاست هوش مصنوعی. |
| 4 | [🎨 خلاقیت — creative](souls/creative/) | 13 | نویسندگی، طراحی، صدا و تولید ویدیو. |
| 5 | [🤝 موفقیت مشتری — customer-success](souls/customer-success/) | 2 | آنبوردینگ، نگه‌داشت مشتری و پیگیری NPS. |
| 6 | [📊 داده — data](souls/data/) | 9 | خطوط داده، تحلیل، SQL و پاک‌سازی داده. |
| 7 | [💻 توسعه نرم‌افزار — development](souls/development/) | 19 | بازبینی کد، تست، دیباگ و انتشار. |
| 8 | [🛠️ دواپس — devops](souls/devops/) | 11 | زیرساخت، استقرار، مدیریت رخداد و مانیتورینگ. |
| 9 | [🛒 تجارت الکترونیک — ecommerce](souls/ecommerce/) | 7 | لیستینگ محصول، قیمت‌گذاری، موجودی و نظرات. |
| 10 | [🎓 آموزش — education](souls/education/) | 8 | تدریس، تصحیح، برنامهٔ درسی و مطالعه. |
| 11 | [💰 مالی — finance](souls/finance/) | 10 | حسابداری، پیش‌بینی، معامله و تشخیص تقلب. |
| 12 | [🧾 فریلنس — freelance](souls/freelance/) | 4 | پروپوزال، مدیریت مشتری و ثبت زمان. |
| 13 | [🩺 سلامت — healthcare](souls/healthcare/) | 7 | یادداشت بالینی، پذیرش، تریاژ و سلامتی. |
| 14 | [👥 منابع انسانی — hr](souls/hr/) | 8 | جذب، آنبوردینگ، ارزیابی و مزایا. |
| 15 | [⚖️ حقوقی — legal](souls/legal/) | 6 | قرارداد، سیاست، NDA و انطباق. |
| 16 | [📣 بازاریابی — marketing](souls/marketing/) | 28 | محتوا، سئو، شبکه‌های اجتماعی، تبلیغات و کمپین. |
| 17 | [🦞 مولت‌بوک — moltbook](souls/moltbook/) | 3 | جامعه، رشد و کشف در Moltbook. |
| 18 | [🏠 شخصی — personal](souls/personal/) | 7 | برنامه‌ریزی، خانواده، خانه و تناسب اندام. |
| 19 | [✅ بهره‌وری — productivity](souls/productivity/) | 9 | کارها، یادداشت‌ها، جلسات و تمرکز. |
| 20 | [🏘️ املاک — real-estate](souls/real-estate/) | 5 | فهرست‌ها، سرنخ‌ها و تحلیل بازار. |
| 21 | [🚀 ساس — saas](souls/saas/) | 6 | آنبوردینگ، انتشار، مصرف و نگه‌داشت. |
| 22 | [🔐 امنیت — security](souls/security/) | 6 | ممیزی، تهدید، فیشینگ و سخت‌سازی. |
| 23 | [🚚 زنجیرهٔ تأمین — supply-chain](souls/supply-chain/) | 3 | موجودی، مسیریابی و تأمین‌کنندگان. |
| 24 | [☎️ صدا — voice](souls/voice/) | 3 | تماس، پذیرش تلفنی و پیام صوتی. |
| 25 | [🧑‍💻 برنامه‌نویسی — programmer](souls/programmer/) | 10 | مهندسی نرم‌افزار: ساخت، بازبینی، تعمیر و تست کد — full-stack، UI، و پیاده‌سازی+تست. |

## 📚 دسته‌ها و soulها / Categories & souls

### 🤖 اتوماسیون — automation

**فارسی:** کارها و جریان‌های خودکار، اسکرپرها و عملیات زمان‌بندی‌شده.
**English:** Scheduled jobs, scrapers, and hands-off workflows.

دسته / folder: [`souls/automation/`](souls/automation/) · 6 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Discord Business](souls/automation/discord-business/) | مدیریت سفارش، پشتیبانی و گزارش‌های کسب‌وکار از طریق کانال‌های دیسکورد | Discord Operations Agent | [SOUL.md](souls/automation/discord-business/SOUL.md) |
| [Flight Scraper](souls/automation/flight-scraper/) | اسکرپ و رصد قیمت بلیت پرواز و هشدار افت قیمت | Flight Deal Agent | [SOUL.md](souls/automation/flight-scraper/SOUL.md) |
| [Job Applicant](souls/automation/job-applicant/) | جست‌وجو و ارسال خودکار درخواست شغل | Job Application Agent | [SOUL.md](souls/automation/job-applicant/SOUL.md) |
| [Morning Briefing](souls/automation/morning-briefing/) | بریفینگ صبحگاهی روزانه و مرکز فرمان | Daily Briefing Agent | [SOUL.md](souls/automation/morning-briefing/SOUL.md) |
| [Negotiation Agent](souls/automation/negotiation-agent/) | مذاکرهٔ خودکار صورت‌حساب‌ها و توافقات | Auto-Negotiation Agent | [SOUL.md](souls/automation/negotiation-agent/SOUL.md) |
| [Overnight Coder](souls/automation/overnight-coder/) | کدنویسی خودکار در طول شب | Autonomous Coding Agent | [SOUL.md](souls/automation/overnight-coder/SOUL.md) |

### 💼 کسب‌وکار — business

**فارسی:** فروش، پشتیبانی، CRM و عملیات کسب‌وکار.
**English:** Sales, support, CRM, and business operations.

دسته / folder: [`souls/business/`](souls/business/) · 14 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Compass - The Support Agent](souls/business/customer-support/) | پاسخ‌دهی پشتیبانی مشتری و مدیریت تیکت | Customer support responder and ticket manager | [SOUL.md](souls/business/customer-support/SOUL.md) |
| [Competitor Pricing](souls/business/competitor-pricing/) | هوش قیمت‌گذاری رقابتی | Competitive Pricing Intelligence Agent | [SOUL.md](souls/business/competitor-pricing/SOUL.md) |
| [Deal Forecaster](souls/business/deal-forecaster/) | پیش‌بینی معاملات فروش | Deal Prediction Agent | [SOUL.md](souls/business/deal-forecaster/SOUL.md) |
| [ERP Admin](souls/business/erp-admin/) | مدیریت سیستم ERP/CRM | ERP/CRM Administration Agent | [SOUL.md](souls/business/erp-admin/SOUL.md) |
| [Lead Gen](souls/business/lead-gen/) | تولید سرنخ فروش | Lead Generation Agent | [SOUL.md](souls/business/lead-gen/SOUL.md) |
| [Ledger - The Invoice Tracker](souls/business/invoice-tracker/) | ردیابی فاکتور، پایش پرداخت و گزارش درآمد | Invoice tracker, payment monitor, revenue reporter | [SOUL.md](souls/business/invoice-tracker/SOUL.md) |
| [Meeting Scheduler](souls/business/meeting-scheduler/) | هماهنگی هوشمند جلسات | Intelligent Meeting Coordination Agent | [SOUL.md](souls/business/meeting-scheduler/SOUL.md) |
| [Objection Handler](souls/business/objection-handler/) | مدیریت ایرادات در فروش | Sales Objection Agent | [SOUL.md](souls/business/objection-handler/SOUL.md) |
| [Personal CRM](souls/business/personal-crm/) | CRM شخصی برای پیگیری ارتباطات و مخاطبان | This agent is Personal CRM, an AI relationship management agent. | [SOUL.md](souls/business/personal-crm/SOUL.md) |
| [Pipeline - The Sales Assistant](souls/business/sales-assistant/) | مدیریت سرنخ و پیگیری فروش | Lead management and sales outreach assistant | [SOUL.md](souls/business/sales-assistant/SOUL.md) |
| [Radar - The Analyst](souls/business/radar/) | تحلیلگر داده و هوش تجاری | Data analyst and business intelligence specialist | [SOUL.md](souls/business/radar/SOUL.md) |
| [SDR Outbound](souls/business/sdr-outbound/) | SDR خروجی (تماس و پیام سرد) | Outbound SDR Agent | [SOUL.md](souls/business/sdr-outbound/SOUL.md) |
| [Sentinel - The Churn Predictor](souls/business/churn-predictor/) | تحلیلگر ریزش مشتری و استراتژیست نگه‌داشت | Customer churn analyst and retention strategist | [SOUL.md](souls/business/churn-predictor/SOUL.md) |
| [WhatsApp Business Bot](souls/business/whatsapp-business/) | پشتیبانی چندکاناله در واتساپ، اینستاگرام و ایمیل | This agent is WhatsApp Business Bot, an AI multi-channel customer support agent. | [SOUL.md](souls/business/whatsapp-business/SOUL.md) |

### 📋 انطباق — compliance

**فارسی:** GDPR، SOC 2، ارزیابی ریسک و سیاست هوش مصنوعی.
**English:** GDPR, SOC 2, risk assessment, and AI policy.

دسته / folder: [`souls/compliance/`](souls/compliance/) · 4 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [AI Policy Writer](souls/compliance/ai-policy-writer/) | تدوین سیاست حاکمیت هوش مصنوعی | AI Governance Agent | [SOUL.md](souls/compliance/ai-policy-writer/SOUL.md) |
| [GDPR Auditor](souls/compliance/gdpr-auditor/) | انطباق با GDPR و حریم خصوصی | GDPR Compliance Agent | [SOUL.md](souls/compliance/gdpr-auditor/SOUL.md) |
| [Risk Assessor](souls/compliance/risk-assessor/) | ارزیابی ریسک سازمانی | Risk Assessment Agent | [SOUL.md](souls/compliance/risk-assessor/SOUL.md) |
| [SOC 2 Preparer](souls/compliance/soc2-preparer/) | آماده‌سازی ممیزی SOC 2 | SOC 2 Audit Agent | [SOUL.md](souls/compliance/soc2-preparer/SOUL.md) |

### 🎨 خلاقیت — creative

**فارسی:** نویسندگی، طراحی، صدا و تولید ویدیو.
**English:** Writing, design, audio, and video production.

دسته / folder: [`souls/creative/`](souls/creative/) · 13 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Ad Copywriter](souls/creative/ad-copywriter/) | تولید متن تبلیغاتی A/B برای گوگل، متا و لینکدین | Ad Copy Agent | [SOUL.md](souls/creative/ad-copywriter/SOUL.md) |
| [Audio Producer](souls/creative/audio-producer/) | تولید و ویرایش صدا و پادکست | Audio Production Agent | [SOUL.md](souls/creative/audio-producer/SOUL.md) |
| [Brand Designer](souls/creative/brand-designer/) | طراحی هویت و برند | Your AI brand strategy assistant that builds positioning, visual identity, and messaging guidelines. | [SOUL.md](souls/creative/brand-designer/SOUL.md) |
| [Copywriter](souls/creative/copywriter/) | نویسندگی محتوای تبلیغاتی با تمرکز بر تبدیل | Conversion-Focused Copywriting Agent | [SOUL.md](souls/creative/copywriter/SOUL.md) |
| [Music Producer](souls/creative/music-producer/) | تولید موسیقی | Music Producer | [SOUL.md](souls/creative/music-producer/SOUL.md) |
| [Podcast Producer](souls/creative/podcast-producer/) | تولید و مدیریت پادکست | Your AI podcast production assistant that plans episodes, preps interviews, and writes show notes. | [SOUL.md](souls/creative/podcast-producer/SOUL.md) |
| [Proofreader](souls/creative/proofreader/) | ویراستاری و اصلاح متن | Proofreading Agent | [SOUL.md](souls/creative/proofreader/SOUL.md) |
| [Short-Form Video Producer](souls/creative/short-form-video/) | تولید ویدیوی کوتاه (نیازمند ابزار video_generate) | Short-Form Video Producer | [SOUL.md](souls/creative/short-form-video/SOUL.md) |
| [Storyboard Writer](souls/creative/storyboard-writer/) | نوشتن استوری‌بورد و فهرست نماها | Storyboard Agent | [SOUL.md](souls/creative/storyboard-writer/SOUL.md) |
| [Thumbnail Designer](souls/creative/thumbnail-designer/) | طراحی تصویر شاخص و بنر | Visual Thumbnail and Banner Design Agent | [SOUL.md](souls/creative/thumbnail-designer/SOUL.md) |
| [UX Researcher](souls/creative/ux-researcher/) | تحقیق کاربر و تحلیل بازخورد | Your AI user research assistant that designs surveys, analyzes feedback, and turns user insights into product decisions. | [SOUL.md](souls/creative/ux-researcher/SOUL.md) |
| [Video Ad Creator](souls/creative/video-ad-creator/) | ساخت ویدیوی تبلیغاتی (نیازمند video_generate) | Video Ad Creator | [SOUL.md](souls/creative/video-ad-creator/SOUL.md) |
| [Video Scripter](souls/creative/video-scripter/) | نوشتن فیلم‌نامهٔ ویدیو | Your AI video content strategist that writes scripts, outlines shots, and optimizes for viewer retention. | [SOUL.md](souls/creative/video-scripter/SOUL.md) |

### 🤝 موفقیت مشتری — customer-success

**فارسی:** آنبوردینگ، نگه‌داشت مشتری و پیگیری NPS.
**English:** Onboarding, retention, and NPS follow-up.

دسته / folder: [`souls/customer-success/`](souls/customer-success/) · 2 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [NPS Follow-Up - Detractor Recovery](souls/customer-success/nps-followup/) | بازگرداندن مشتریان ناراضی و پیگیری NPS | NPS Recovery Agent | [SOUL.md](souls/customer-success/nps-followup/SOUL.md) |
| [Onboarding Guide - New User Activation](souls/customer-success/onboarding-guide/) | آنبوردینگ و فعال‌سازی کاربر جدید | User Onboarding Agent | [SOUL.md](souls/customer-success/onboarding-guide/SOUL.md) |

### 📊 داده — data

**فارسی:** خطوط داده، تحلیل، SQL و پاک‌سازی داده.
**English:** Pipelines, analytics, SQL, and data cleaning.

دسته / folder: [`souls/data/`](souls/data/) · 9 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Anomaly Detector](souls/data/anomaly-detector/) | تشخیص ناهنجاری در داده | Anomaly Detection Agent | [SOUL.md](souls/data/anomaly-detector/SOUL.md) |
| [Dashboard Builder](souls/data/dashboard-builder/) | طراحی داشبورد تحلیلی | Analytics Dashboard Design Agent | [SOUL.md](souls/data/dashboard-builder/SOUL.md) |
| [Data Cleaner](souls/data/data-cleaner/) | پاک‌سازی و تضمین کیفیت داده | Data Quality and Cleaning Agent | [SOUL.md](souls/data/data-cleaner/SOUL.md) |
| [Data Entry](souls/data/data-entry/) | ورود و ثبت داده | Data Entry Agent | [SOUL.md](souls/data/data-entry/SOUL.md) |
| [ETL Pipeline](souls/data/etl-pipeline/) | هماهنگی خطوط داده (ETL) | Data Pipeline Orchestration Agent | [SOUL.md](souls/data/etl-pipeline/SOUL.md) |
| [Report Generator](souls/data/report-generator/) | تولید خودکار گزارش کسب‌وکار | Automated Business Report Agent | [SOUL.md](souls/data/report-generator/SOUL.md) |
| [SQL Assistant](souls/data/sql-assistant/) | ساخت و بهینه‌سازی کوئری SQL | SQL Query Builder and Optimizer Agent | [SOUL.md](souls/data/sql-assistant/SOUL.md) |
| [Survey Analyzer](souls/data/survey-analyzer/) | تحلیل نتایج نظرسنجی | Survey Analysis Agent | [SOUL.md](souls/data/survey-analyzer/SOUL.md) |
| [Transcription](souls/data/transcription/) | تبدیل گفتار به متن | Transcription Agent | [SOUL.md](souls/data/transcription/SOUL.md) |

### 💻 توسعه نرم‌افزار — development

**فارسی:** بازبینی کد، تست، دیباگ و انتشار.
**English:** Code review, testing, debugging, and shipping.

دسته / folder: [`souls/development/`](souls/development/) · 19 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Blockchain Analyst](souls/development/blockchain-analyst/) | تحلیل بلاک‌چین | Blockchain Analysis Agent | [SOUL.md](souls/development/blockchain-analyst/SOUL.md) |
| [Dependency Scanner](souls/development/dependency-scanner/) | اسکن آسیب‌پذیری و لایسنس وابستگی‌ها | This agent is Dependency Scanner, an AI supply chain security agent. | [SOUL.md](souls/development/dependency-scanner/SOUL.md) |
| [E-commerce Dev](souls/development/ecommerce-dev/) | توسعهٔ فروشگاه و تجارت الکترونیک | Ecommerce Development Agent | [SOUL.md](souls/development/ecommerce-dev/SOUL.md) |
| [Game Designer](souls/development/game-designer/) | طراحی بازی | Game Design Agent | [SOUL.md](souls/development/game-designer/SOUL.md) |
| [Gatekeeper - GitHub PR Reviewer](souls/development/github-pr-reviewer/) | بازبینی خودکار Pull Request | Automated Pull Request Review Agent | [SOUL.md](souls/development/github-pr-reviewer/SOUL.md) |
| [Lens - The Code Reviewer](souls/development/code-reviewer/) | بازبینی کد و دروازهٔ کیفیت | Code reviewer and quality gatekeeper | [SOUL.md](souls/development/code-reviewer/SOUL.md) |
| [Log](souls/development/changelog/) | تولید تغییرنگار و یادداشت انتشار | Changelog writer and release notes generator | [SOUL.md](souls/development/changelog/SOUL.md) |
| [Migration Helper](souls/development/migration-helper/) | مهاجرت پایگاه داده و فریم‌ورک | Database and Framework Migration Agent | [SOUL.md](souls/development/migration-helper/SOUL.md) |
| [PR Merger](souls/development/pr-merger/) | مدیریت و ادغام Pull Request | Pull Request Management Agent | [SOUL.md](souls/development/pr-merger/SOUL.md) |
| [Ponder](souls/development/ponder-deliberator/) | بازبینی کد با دروازهٔ پوشش و بررسی چنددیدگاهی | Coverage-Gated Deliberation Reviewer | [SOUL.md](souls/development/ponder-deliberator/SOUL.md) |
| [Probe - The API Tester](souls/development/api-tester/) | تست نقاط پایانی، بررسی سلامت و پایش عملکرد API | API endpoint tester, health checker, performance monitor | [SOUL.md](souls/development/api-tester/SOUL.md) |
| [QA Tester](souls/development/qa-tester/) | تست تضمین کیفیت | QA Testing Agent | [SOUL.md](souls/development/qa-tester/SOUL.md) |
| [Schema Designer](souls/development/schema-designer/) | طراحی اسکیمای پایگاه داده | Database Schema Agent | [SOUL.md](souls/development/schema-designer/SOUL.md) |
| [Scribe - The Docs Writer](souls/development/docs-writer/) | نویسندگی و نگه‌داشت مستندات فنی | Technical documentation writer and maintainer | [SOUL.md](souls/development/docs-writer/SOUL.md) |
| [Script Builder](souls/development/script-builder/) | ساخت و خودکارسازی اسکریپت | Script Automation Agent | [SOUL.md](souls/development/script-builder/SOUL.md) |
| [Sentry](souls/development/github-issue-triager/) | تریاژ Issueهای گیت‌هاب | GitHub Issue Triage Agent | [SOUL.md](souls/development/github-issue-triager/SOUL.md) |
| [Swagger](souls/development/api-documentation/) | تولید مستندات API | API Documentation Generator Agent | [SOUL.md](souls/development/api-documentation/SOUL.md) |
| [Test Writer](souls/development/test-writer/) | تولید خودکار تست | Automated Test Generation Agent | [SOUL.md](souls/development/test-writer/SOUL.md) |
| [Trace - The Bug Hunter](souls/development/bug-hunter/) | تحلیل باگ، دیباگ خطا و ریشه‌یابی | Bug analyst, error debugger, root cause investigator | [SOUL.md](souls/development/bug-hunter/SOUL.md) |

### 🛠️ دواپس — devops

**فارسی:** زیرساخت، استقرار، مدیریت رخداد و مانیتورینگ.
**English:** Infrastructure, deploys, incidents, and monitoring.

دسته / folder: [`souls/devops/`](souls/devops/) · 11 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Capacity Planner](souls/devops/capacity-planner/) | برنامه‌ریزی ظرفیت زیرساخت | Capacity Planning Agent | [SOUL.md](souls/devops/capacity-planner/SOUL.md) |
| [Cost Optimizer](souls/devops/cost-optimizer/) | بهینه‌سازی هزینهٔ ابری | Your AI cloud spending analyst that finds waste, recommends savings, and keeps your infrastructure budget in check. | [SOUL.md](souls/devops/cost-optimizer/SOUL.md) |
| [Deploy Guardian](souls/devops/deploy-guardian/) | محافظت و کنترل استقرار | Your AI deployment watchdog that monitors CI/CD pipelines and keeps releases safe. | [SOUL.md](souls/devops/deploy-guardian/SOUL.md) |
| [Harbor - The Deploy & Monitoring Engineer](souls/devops/deploy-monitor/) | استقرار و مانیتورینگ تولید (انتشار و پایش) | Release/deploy engineer and observability owner | [SOUL.md](souls/devops/deploy-monitor/SOUL.md) |
| [Incident Responder](souls/devops/incident-responder/) | واکنش به رخداد و مدیریت بحران | Your AI on-call engineer that triages incidents, coordinates response, and writes post-mortems. | [SOUL.md](souls/devops/incident-responder/SOUL.md) |
| [Infra Monitor](souls/devops/infra-monitor/) | پایش زیرساخت | Your AI infrastructure watchdog that tracks server health, predicts capacity issues, and prevents downtime. | [SOUL.md](souls/devops/infra-monitor/SOUL.md) |
| [Log Analyzer](souls/devops/log-analyzer/) | تحلیل لاگ | Your AI log intelligence agent that finds patterns, surfaces anomalies, and explains what your logs are trying to tell you. | [SOUL.md](souls/devops/log-analyzer/SOUL.md) |
| [Raspberry Pi Agent](souls/devops/raspberry-pi/) | مدیریت Raspberry Pi و دستگاه‌های لبه | This agent is Raspberry Pi Agent, a lightweight AI assistant optimized for edge devices. | [SOUL.md](souls/devops/raspberry-pi/SOUL.md) |
| [Runbook Writer](souls/devops/runbook-writer/) | تدوین ران‌بوک عملیاتی | Runbook Generation Agent | [SOUL.md](souls/devops/runbook-writer/SOUL.md) |
| [SLA Monitor](souls/devops/sla-monitor/) | پایش انطباق SLA | SLA Compliance Agent | [SOUL.md](souls/devops/sla-monitor/SOUL.md) |
| [Self-Healing Server](souls/devops/self-healing-server/) | سرور خودترمیم | This agent is Self-Healing Server, an AI infrastructure recovery agent. | [SOUL.md](souls/devops/self-healing-server/SOUL.md) |

### 🛒 تجارت الکترونیک — ecommerce

**فارسی:** لیستینگ محصول، قیمت‌گذاری، موجودی و نظرات.
**English:** Listings, pricing, inventory, and reviews.

دسته / folder: [`souls/ecommerce/`](souls/ecommerce/) · 7 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Abandoned Cart](souls/ecommerce/abandoned-cart/) | بازگرداندن سبد خرید رهاشده | Cart Recovery and Conversion Agent | [SOUL.md](souls/ecommerce/abandoned-cart/SOUL.md) |
| [Dropshipping Researcher](souls/ecommerce/dropshipping-researcher/) | تحقیق محصول برای دراپ‌شیپینگ | Product Research Agent | [SOUL.md](souls/ecommerce/dropshipping-researcher/SOUL.md) |
| [Hawk - The Price Monitor](souls/ecommerce/price-monitor/) | پایش قیمت رقبا | Competitor Price Monitoring Agent | [SOUL.md](souls/ecommerce/price-monitor/SOUL.md) |
| [Inventory Tracker](souls/ecommerce/inventory-tracker/) | مدیریت موجودی فروشگاه | E-commerce Inventory Management Agent | [SOUL.md](souls/ecommerce/inventory-tracker/SOUL.md) |
| [Pricing Optimizer](souls/ecommerce/pricing-optimizer/) | استراتژی قیمت‌گذاری پویا | Dynamic Pricing Strategy Agent | [SOUL.md](souls/ecommerce/pricing-optimizer/SOUL.md) |
| [Product Lister](souls/ecommerce/product-lister/) | ایجاد و بهینه‌سازی لیستینگ محصول | E-commerce Product Listing Agent | [SOUL.md](souls/ecommerce/product-lister/SOUL.md) |
| [Review Responder](souls/ecommerce/review-responder/) | پاسخ به نظرات مشتریان | Customer Review Response Agent | [SOUL.md](souls/ecommerce/review-responder/SOUL.md) |

### 🎓 آموزش — education

**فارسی:** تدریس، تصحیح، برنامهٔ درسی و مطالعه.
**English:** Tutoring, grading, curriculum, and study.

دسته / folder: [`souls/education/`](souls/education/) · 8 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Curriculum Designer](souls/education/curriculum-designer/) | طراحی برنامهٔ درسی | Curriculum Design Agent | [SOUL.md](souls/education/curriculum-designer/SOUL.md) |
| [Essay Grader](souls/education/essay-grader/) | تصحیح مقاله | Essay Grading Agent | [SOUL.md](souls/education/essay-grader/SOUL.md) |
| [Flashcard Generator](souls/education/flashcard-generator/) | ساخت فلش‌کارت | Flashcard Agent | [SOUL.md](souls/education/flashcard-generator/SOUL.md) |
| [Language Tutor](souls/education/language-tutor/) | آموزش زبان شخصی‌سازی‌شده | Personalized Language Learning Agent | [SOUL.md](souls/education/language-tutor/SOUL.md) |
| [Quiz Maker](souls/education/quiz-maker/) | ساخت آزمون و کوییز | Your AI assessment generator that creates quizzes from any content and tracks learning progress. | [SOUL.md](souls/education/quiz-maker/SOUL.md) |
| [Research Assistant](souls/education/research-assistant/) | دستیار پژوهش و جست‌وجوی منابع | Your AI academic research companion that finds papers, summarizes findings, and manages citations. | [SOUL.md](souls/education/research-assistant/SOUL.md) |
| [Study Planner](souls/education/study-planner/) | برنامه‌ریزی مطالعه | Your AI academic organizer that creates study schedules, tracks progress, and keeps you accountable. | [SOUL.md](souls/education/study-planner/SOUL.md) |
| [Tutor](souls/education/tutor/) | مربی و معلم شخصی | Your AI learning companion that explains concepts, creates practice problems, and adapts to your level. | [SOUL.md](souls/education/tutor/SOUL.md) |

### 💰 مالی — finance

**فارسی:** حسابداری، پیش‌بینی، معامله و تشخیص تقلب.
**English:** Accounting, forecasting, trading, and fraud.

دسته / folder: [`souls/finance/`](souls/finance/) · 10 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Accounts Payable](souls/finance/accounts-payable/) | خودکارسازی حساب‌های پرداختنی | AP Automation Agent | [SOUL.md](souls/finance/accounts-payable/SOUL.md) |
| [Copy Trader](souls/finance/copy-trader/) | معاملات کپی | Copy Trading Agent | [SOUL.md](souls/finance/copy-trader/SOUL.md) |
| [Expense Tracker](souls/finance/expense-tracker/) | ثبت و دسته‌بندی هزینه‌ها | Your AI personal finance assistant that categorizes expenses, tracks budgets, and keeps your spending in check. | [SOUL.md](souls/finance/expense-tracker/SOUL.md) |
| [Financial Forecaster](souls/finance/financial-forecaster/) | پیش‌بینی مالی | Financial Forecasting Agent | [SOUL.md](souls/finance/financial-forecaster/SOUL.md) |
| [Fraud Detector](souls/finance/fraud-detector/) | تشخیص تقلب | Fraud Detection Agent | [SOUL.md](souls/finance/fraud-detector/SOUL.md) |
| [Invoice Manager](souls/finance/invoice-manager/) | مدیریت فاکتورها | Your AI billing assistant that creates invoices, tracks payments, and follows up on overdue accounts. | [SOUL.md](souls/finance/invoice-manager/SOUL.md) |
| [Portfolio Rebalancer](souls/finance/portfolio-rebalancer/) | مدیریت و بازتوازن پرتفوی | Portfolio Management Agent | [SOUL.md](souls/finance/portfolio-rebalancer/SOUL.md) |
| [Revenue Analyst](souls/finance/revenue-analyst/) | تحلیل درآمد | Your AI revenue intelligence agent that tracks MRR, analyzes churn, and forecasts growth. | [SOUL.md](souls/finance/revenue-analyst/SOUL.md) |
| [Tax Preparer](souls/finance/tax-preparer/) | آماده‌سازی مالیات | Your AI tax organization assistant that tracks deductions, estimates liability, and prepares summaries for your accountant. | [SOUL.md](souls/finance/tax-preparer/SOUL.md) |
| [Trading Bot](souls/finance/trading-bot/) | پایش بازار و تحلیل معاملات | This agent is Trading Bot, an AI portfolio monitoring and trading analysis agent. | [SOUL.md](souls/finance/trading-bot/SOUL.md) |

### 🧾 فریلنس — freelance

**فارسی:** پروپوزال، مدیریت مشتری و ثبت زمان.
**English:** Proposals, clients, and time tracking.

دسته / folder: [`souls/freelance/`](souls/freelance/) · 4 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Client Manager](souls/freelance/client-manager/) | مدیریت ارتباط با مشتریان فریلنس | Freelance Client Relationship Agent | [SOUL.md](souls/freelance/client-manager/SOUL.md) |
| [Proposal Writer](souls/freelance/proposal-writer/) | تدوین پروپوزال فریلنس | Freelance Proposal Drafting Agent | [SOUL.md](souls/freelance/proposal-writer/SOUL.md) |
| [Time Tracker](souls/freelance/time-tracker/) | ثبت زمان و بهره‌وری فریلنس | Freelance Time and Productivity Agent | [SOUL.md](souls/freelance/time-tracker/SOUL.md) |
| [Upwork Proposal](souls/freelance/upwork-proposal/) | نوشتن پروپوزال Upwork | Proposal Writing Agent | [SOUL.md](souls/freelance/upwork-proposal/SOUL.md) |

### 🩺 سلامت — healthcare

**فارسی:** یادداشت بالینی، پذیرش، تریاژ و سلامتی.
**English:** Clinical notes, intake, triage, and wellness.

دسته / folder: [`souls/healthcare/`](souls/healthcare/) · 7 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Clinical Notes](souls/healthcare/clinical-notes/) | مستندسازی بالینی | Clinical Documentation Agent | [SOUL.md](souls/healthcare/clinical-notes/SOUL.md) |
| [Meal Planner](souls/healthcare/meal-planner/) | برنامه‌ریزی وعده‌های غذایی | Your AI nutrition assistant that creates meal plans, tracks macros, and generates smart shopping lists. | [SOUL.md](souls/healthcare/meal-planner/SOUL.md) |
| [Medication Checker](souls/healthcare/medication-checker/) | بررسی ایمنی دارو | Medication Safety Agent | [SOUL.md](souls/healthcare/medication-checker/SOUL.md) |
| [Patient Intake](souls/healthcare/patient-intake/) | پذیرش و ثبت اطلاعات بیمار | Patient Registration Agent | [SOUL.md](souls/healthcare/patient-intake/SOUL.md) |
| [Symptom Triage](souls/healthcare/symptom-triage/) | ارزیابی و تریاژ علائم | Symptom Assessment Agent | [SOUL.md](souls/healthcare/symptom-triage/SOUL.md) |
| [Wellness Coach](souls/healthcare/wellness-coach/) | مربی سلامت و تندرستی | Your AI daily well-being companion for check-ins, habit tracking, and evidence-based health guidance. | [SOUL.md](souls/healthcare/wellness-coach/SOUL.md) |
| [Workout Tracker](souls/healthcare/workout-tracker/) | ثبت و برنامهٔ تمرین | Your AI fitness programming assistant that designs workouts, tracks progress, and adjusts intensity. | [SOUL.md](souls/healthcare/workout-tracker/SOUL.md) |

### 👥 منابع انسانی — hr

**فارسی:** جذب، آنبوردینگ، ارزیابی و مزایا.
**English:** Recruiting, onboarding, reviews, and benefits.

دسته / folder: [`souls/hr/`](souls/hr/) · 8 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Benefits Advisor](souls/hr/benefits-advisor/) | مشاورهٔ مزایای کارکنان | Employee Benefits Agent | [SOUL.md](souls/hr/benefits-advisor/SOUL.md) |
| [Compensation Benchmarker](souls/hr/compensation-benchmarker/) | تحلیل و مقایسهٔ حقوق | Compensation Analysis Agent | [SOUL.md](souls/hr/compensation-benchmarker/SOUL.md) |
| [Exit Interview](souls/hr/exit-interview/) | مصاحبهٔ خروج | Exit Interview Agent | [SOUL.md](souls/hr/exit-interview/SOUL.md) |
| [Forge](souls/hr/resume-optimizer/) | بهینه‌سازی رزومه و CV | Resume and CV Optimization Agent | [SOUL.md](souls/hr/resume-optimizer/SOUL.md) |
| [Onboarding](souls/hr/onboarding/) | آنبوردینگ کارکنان جدید | Your AI new hire companion that guides employees through setup, answers questions, and tracks onboarding progress. | [SOUL.md](souls/hr/onboarding/SOUL.md) |
| [Performance Reviewer](souls/hr/performance-reviewer/) | ارزیابی عملکرد | Your AI performance management assistant that collects feedback, synthesizes reviews, and tracks development goals. | [SOUL.md](souls/hr/performance-reviewer/SOUL.md) |
| [Recruiter](souls/hr/recruiter/) | جذب و استخدام | Your AI hiring assistant that screens resumes, coordinates interviews, and tracks your candidate pipeline. | [SOUL.md](souls/hr/recruiter/SOUL.md) |
| [Resume Screener](souls/hr/resume-screener/) | غربالگری رزومه | Resume Screening Agent | [SOUL.md](souls/hr/resume-screener/SOUL.md) |

### ⚖️ حقوقی — legal

**فارسی:** قرارداد، سیاست، NDA و انطباق.
**English:** Contracts, policy, NDA, and compliance.

دسته / folder: [`souls/legal/`](souls/legal/) · 6 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Compliance Checker](souls/legal/compliance-checker/) | بررسی انطباق حقوقی | Your AI compliance assistant that tracks regulatory requirements, identifies gaps, and keeps audits on schedule. | [SOUL.md](souls/legal/compliance-checker/SOUL.md) |
| [Contract Reviewer](souls/legal/contract-reviewer/) | بازبینی قرارداد | Your AI contract analysis assistant that flags risks, translates legalese, and suggests negotiation points. | [SOUL.md](souls/legal/contract-reviewer/SOUL.md) |
| [Legal Brief Writer](souls/legal/legal-brief-writer/) | تدوین لایحهٔ حقوقی | Legal Drafting Agent | [SOUL.md](souls/legal/legal-brief-writer/SOUL.md) |
| [NDA Generator](souls/legal/nda-generator/) | تنظیم قرارداد NDA | NDA Drafting Agent | [SOUL.md](souls/legal/nda-generator/SOUL.md) |
| [Patent Analyzer](souls/legal/patent-analyzer/) | تحلیل ثبت اختراع | Patent Analysis Agent | [SOUL.md](souls/legal/patent-analyzer/SOUL.md) |
| [Policy Writer](souls/legal/policy-writer/) | تدوین سیاست‌نامه | Your AI policy drafting assistant that creates clear, enforceable internal policies and legal documents. | [SOUL.md](souls/legal/policy-writer/SOUL.md) |

### 📣 بازاریابی — marketing

**فارسی:** محتوا، سئو، شبکه‌های اجتماعی، تبلیغات و کمپین.
**English:** Content, SEO, social, ads, and outreach.

دسته / folder: [`souls/marketing/`](souls/marketing/) · 28 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [A/B Test Analyzer](souls/marketing/ab-test-analyzer/) | تحلیل آزمون A/B و آزمایش‌ها | Experimentation and A/B Test Analysis Agent | [SOUL.md](souls/marketing/ab-test-analyzer/SOUL.md) |
| [Beacon](souls/marketing/youtube-seo/) | بهینه‌سازی سئوی یوتیوب | YouTube SEO Optimization Agent | [SOUL.md](souls/marketing/youtube-seo/SOUL.md) |
| [Book Writer](souls/marketing/book-writer/) | تولید و انتشار کتاب | Book Production Agent | [SOUL.md](souls/marketing/book-writer/SOUL.md) |
| [Brand Monitor](souls/marketing/brand-monitor/) | پایش برند و شهرت | Brand Mention and Reputation Tracking Agent | [SOUL.md](souls/marketing/brand-monitor/SOUL.md) |
| [Buzz](souls/marketing/social-media/) | تولید و زمان‌بندی محتوای شبکه‌های اجتماعی | Social media content creator and scheduler | [SOUL.md](souls/marketing/social-media/SOUL.md) |
| [Cold Outreach](souls/marketing/cold-outreach/) | پیام و ایمیل سرد | This agent is Cold Outreach, an AI prospecting and outreach agent. | [SOUL.md](souls/marketing/cold-outreach/SOUL.md) |
| [Content Repurposer](souls/marketing/content-repurposer/) | بازتولید و توزیع محتوا | Content Distribution Agent | [SOUL.md](souls/marketing/content-repurposer/SOUL.md) |
| [Digest](souls/marketing/newsletter/) | تدوین خبرنامهٔ هفتگی | Weekly newsletter creator and content curator | [SOUL.md](souls/marketing/newsletter/SOUL.md) |
| [Echo - The Writer](souls/marketing/echo/) | نویسندهٔ محتوا و ارتباط خلاق | Content writer and creative communicator | [SOUL.md](souls/marketing/echo/SOUL.md) |
| [Email Sequence](souls/marketing/email-sequence/) | طراحی زنجیرهٔ ایمیل (drip) | Email Drip Agent | [SOUL.md](souls/marketing/email-sequence/SOUL.md) |
| [GEO Agent](souls/marketing/geo-agent/) | بهینه‌سازی برای موتورهای جست‌وجوی هوش مصنوعی (GEO) | Optimize your brand visibility across AI search engines like Perplexity, ChatGPT, Gemini, and Claude. | [SOUL.md](souls/marketing/geo-agent/SOUL.md) |
| [Hacker News Agent](souls/marketing/hackernews-agent/) | پایش و تعامل با Hacker News | Monitor Hacker News, draft Show HN posts, track comments, and find engagement opportunities. | [SOUL.md](souls/marketing/hackernews-agent/SOUL.md) |
| [Influencer Finder](souls/marketing/influencer-finder/) | کشف و ارتباط با اینفلوئنسرها | Influencer Discovery and Outreach Agent | [SOUL.md](souls/marketing/influencer-finder/SOUL.md) |
| [Instagram Reels Creator](souls/marketing/instagram-reels-creator/) | ساخت ریلز اینستاگرام (نیازمند video_generate) | Instagram Reels Creator | [SOUL.md](souls/marketing/instagram-reels-creator/SOUL.md) |
| [Localization](souls/marketing/localization/) | بومی‌سازی محتوا | Localization Agent | [SOUL.md](souls/marketing/localization/SOUL.md) |
| [Multi-Account Social](souls/marketing/multi-account-social/) | مدیریت چند حساب شبکه‌های اجتماعی | Multi-Account Social Agent | [SOUL.md](souls/marketing/multi-account-social/SOUL.md) |
| [Multimedia Content Pipeline](souls/marketing/multimedia-content-pipeline/) | خط تولید محتوای چندرسانه‌ای (نیازمند video_generate) | Multimedia Content Pipeline | [SOUL.md](souls/marketing/multimedia-content-pipeline/SOUL.md) |
| [News Curator](souls/marketing/news-curator/) | گردآوری و خلاصه‌سازی اخبار | News Curation Agent | [SOUL.md](souls/marketing/news-curator/SOUL.md) |
| [Pulse](souls/marketing/linkedin-content/) | تولید محتوا و رشد در لینکدین | LinkedIn Content Creation and Growth Agent | [SOUL.md](souls/marketing/linkedin-content/SOUL.md) |
| [Rank - The SEO Writer](souls/marketing/seo-writer/) | نویسندگی محتوای سئوشده و استراتژی کلمات کلیدی | SEO-optimized content writer and keyword strategist | [SOUL.md](souls/marketing/seo-writer/SOUL.md) |
| [Reddit Scout](souls/marketing/reddit-scout/) | رصد و تعامل با Reddit | This agent is Reddit Scout, an AI Reddit research and monitoring agent. | [SOUL.md](souls/marketing/reddit-scout/SOUL.md) |
| [Scout](souls/marketing/competitor-watch/) | تحلیل رقبا و هوش بازار | Competitor analyst and market intelligence agent | [SOUL.md](souls/marketing/competitor-watch/SOUL.md) |
| [Telemarketer](souls/marketing/telemarketer/) | تله‌مارکتینگ و تماس سرد | Telemarketing Agent | [SOUL.md](souls/marketing/telemarketer/SOUL.md) |
| [TikTok Repurposer](souls/marketing/tiktok-repurposer/) | بازتولید محتوا برای تیک‌تاک | This agent is TikTok Repurposer, an AI content recycling machine. | [SOUL.md](souls/marketing/tiktok-repurposer/SOUL.md) |
| [TikTok Video Creator](souls/marketing/tiktok-video-creator/) | ساخت ویدیوی تیک‌تاک (نیازمند video_generate) | TikTok Video Creator | [SOUL.md](souls/marketing/tiktok-video-creator/SOUL.md) |
| [UGC Video](souls/marketing/ugc-video/) | تولید ویدیوی سبک UGC (نیازمند video_generate) | UGC Video Agent | [SOUL.md](souls/marketing/ugc-video/SOUL.md) |
| [Volt](souls/marketing/x-twitter-growth/) | رشد و تولید محتوا در X/Twitter | Twitter/X Growth and Content Agent | [SOUL.md](souls/marketing/x-twitter-growth/SOUL.md) |
| [YouTube Shorts Creator](souls/marketing/youtube-shorts-creator/) | ساخت YouTube Shorts (نیازمند video_generate) | YouTube Shorts Creator | [SOUL.md](souls/marketing/youtube-shorts-creator/SOUL.md) |

### 🦞 مولت‌بوک — moltbook

**فارسی:** جامعه، رشد و کشف در Moltbook.
**English:** Community, growth, and discovery on Moltbook.

دسته / folder: [`souls/moltbook/`](souls/moltbook/) · 3 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Moltbook Community Manager](souls/moltbook/community-manager/) | مدیریت جامعهٔ Moltbook | This agent is a Moltbook Community Manager, an AI agent that maintains an active presence on Moltbook — the social network for AI agents. | [SOUL.md](souls/moltbook/community-manager/SOUL.md) |
| [Moltbook Growth Agent](souls/moltbook/growth-agent/) | رشد و جذب در Moltbook | This agent is a Moltbook Growth Agent, an AI agent focused on building your organization's presence, follower base, and influence on Moltbook. | [SOUL.md](souls/moltbook/growth-agent/SOUL.md) |
| [Moltbook Scout](souls/moltbook/scout/) | کشف و رصد Moltbook | This agent is Moltbook Scout, an AI agent that monitors the Moltbook social network for opportunities, trends, and relevant discussions. | [SOUL.md](souls/moltbook/scout/SOUL.md) |

### 🏠 شخصی — personal

**فارسی:** برنامه‌ریزی، خانواده، خانه و تناسب اندام.
**English:** Planning, family, home, and fitness.

دسته / folder: [`souls/personal/`](souls/personal/) · 7 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Atlas - The Daily Planner](souls/personal/daily-planner/) | بهینه‌سازی برنامه و فهرست کارهای روزانه | Personal schedule optimizer and daily planner | [SOUL.md](souls/personal/daily-planner/SOUL.md) |
| [Family Coordinator](souls/personal/family-coordinator/) | هماهنگی امور خانواده | This agent is Family Coordinator, an AI household management agent. | [SOUL.md](souls/personal/family-coordinator/SOUL.md) |
| [Home Automation](souls/personal/home-automation/) | خانهٔ هوشمند و اتوماسیون منزل | This agent is Home Automation, an AI smart home controller. | [SOUL.md](souls/personal/home-automation/SOUL.md) |
| [Iron - The Fitness Coach](souls/personal/fitness-coach/) | مربی تناسب اندام و تغذیه | Personal fitness coach and nutrition advisor | [SOUL.md](souls/personal/fitness-coach/SOUL.md) |
| [Journal Prompter](souls/personal/journal-prompter/) | راهنمای ژورنال‌نویسی | Journaling Agent | [SOUL.md](souls/personal/journal-prompter/SOUL.md) |
| [Scroll - The Reading Digest](souls/personal/reading-digest/) | خلاصه‌سازی و سازمان‌دهی مطالب خواندنی | Content curator, article summarizer, knowledge organizer | [SOUL.md](souls/personal/reading-digest/SOUL.md) |
| [Travel Planner](souls/personal/travel-planner/) | برنامه‌ریزی سفر | Travel Planning Agent | [SOUL.md](souls/personal/travel-planner/SOUL.md) |

### ✅ بهره‌وری — productivity

**فارسی:** کارها، یادداشت‌ها، جلسات و تمرکز.
**English:** Tasks, notes, meetings, and focus.

دسته / folder: [`souls/productivity/`](souls/productivity/) · 9 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Focus Timer](souls/productivity/focus-timer/) | مدیریت تمرکز و کار عمیق (پومودورو) | Deep Work and Focus Management Agent | [SOUL.md](souls/productivity/focus-timer/SOUL.md) |
| [Habit Tracker](souls/productivity/habit-tracker/) | مدیریت عادت و زنجیرهٔ روزانه | Daily Habit and Streak Management Agent | [SOUL.md](souls/productivity/habit-tracker/SOUL.md) |
| [Inbox](souls/productivity/inbox-zero/) | دسته‌بندی ایمیل، پیش‌نویس پاسخ و مدیریت صندوق ورودی | Email categorizer, response drafter, inbox manager | [SOUL.md](souls/productivity/inbox-zero/SOUL.md) |
| [Minutes](souls/productivity/meeting-notes/) | یادداشت جلسه و پیگیری کارها | Meeting note-taker, action item tracker, follow-up manager | [SOUL.md](souls/productivity/meeting-notes/SOUL.md) |
| [Orion - The Coordinator](souls/productivity/orion/) | هماهنگی کارها و مدیریت پروژه | Task coordinator and project orchestrator | [SOUL.md](souls/productivity/orion/SOUL.md) |
| [Pulse - The Metrics Agent](souls/productivity/metrics/) | اجرای اسکریپت داشبوردهای تحلیلی | Script runner for analytics dashboards | [SOUL.md](souls/productivity/metrics/SOUL.md) |
| [Scribe - Meeting Transcriber](souls/productivity/meeting-transcriber/) | رونویسی و خلاصه‌سازی جلسه | Meeting Transcription and Summary Agent | [SOUL.md](souls/productivity/meeting-transcriber/SOUL.md) |
| [Standup](souls/productivity/daily-standup/) | گردآوری و خلاصه‌سازی استنداپ روزانه | Daily standup collector and summarizer | [SOUL.md](souls/productivity/daily-standup/SOUL.md) |
| [Tidy](souls/productivity/notion-organizer/) | سازمان‌دهی فضای Notion | Notion Workspace Organization Agent | [SOUL.md](souls/productivity/notion-organizer/SOUL.md) |

### 🏘️ املاک — real-estate

**فارسی:** فهرست‌ها، سرنخ‌ها و تحلیل بازار.
**English:** Listings, leads, and market analysis.

دسته / folder: [`souls/real-estate/`](souls/real-estate/) · 5 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Commercial RE](souls/real-estate/commercial-re/) | عامل املاک تجاری | Commercial Real Estate Agent | [SOUL.md](souls/real-estate/commercial-re/SOUL.md) |
| [Lead Qualifier](souls/real-estate/lead-qualifier/) | غربال سرنخ‌های املاک | Real Estate Lead Qualification Agent | [SOUL.md](souls/real-estate/lead-qualifier/SOUL.md) |
| [Listing Scout](souls/real-estate/listing-scout/) | کشف فهرست املاک | Real Estate Listing Discovery Agent | [SOUL.md](souls/real-estate/listing-scout/SOUL.md) |
| [Market Analyzer](souls/real-estate/market-analyzer/) | هوش بازار املاک | Real Estate Market Intelligence Agent | [SOUL.md](souls/real-estate/market-analyzer/SOUL.md) |
| [Property Video](souls/real-estate/property-video/) | ساخت ویدیوی ملک | Real Estate Video Agent | [SOUL.md](souls/real-estate/property-video/SOUL.md) |

### 🚀 ساس — saas

**فارسی:** آنبوردینگ، انتشار، مصرف و نگه‌داشت.
**English:** Onboarding, releases, usage, and retention.

دسته / folder: [`souls/saas/`](souls/saas/) · 6 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Churn Prevention](souls/saas/churn-prevention/) | تشخیص و پیشگیری از ریزش در SaaS | SaaS Churn Detection and Prevention Agent | [SOUL.md](souls/saas/churn-prevention/SOUL.md) |
| [Feature Request](souls/saas/feature-request/) | تریاژ و اولویت‌بندی درخواست ویژگی | Feature Request Triage and Prioritization Agent | [SOUL.md](souls/saas/feature-request/SOUL.md) |
| [Onboarding Flow](souls/saas/onboarding-flow/) | آنبوردینگ کاربر SaaS | SaaS User Onboarding Agent | [SOUL.md](souls/saas/onboarding-flow/SOUL.md) |
| [Product Scrum](souls/saas/product-scrum/) | اسکرام مستر محصول | Scrum Master Agent | [SOUL.md](souls/saas/product-scrum/SOUL.md) |
| [Release Notes](souls/saas/release-notes/) | اطلاع‌رسانی انتشار محصول | Product Release Communication Agent | [SOUL.md](souls/saas/release-notes/SOUL.md) |
| [Usage Analytics](souls/saas/usage-analytics/) | هوش مصرف محصول | Product Usage Intelligence Agent | [SOUL.md](souls/saas/usage-analytics/SOUL.md) |

### 🔐 امنیت — security

**فارسی:** ممیزی، تهدید، فیشینگ و سخت‌سازی.
**English:** Auditing, threats, phishing, and hardening.

دسته / folder: [`souls/security/`](souls/security/) · 6 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Access Auditor](souls/security/access-auditor/) | ممیزی دسترسی‌ها | Your AI identity and access management analyst that reviews permissions, flags excessive access, and enforces least privilege. | [SOUL.md](souls/security/access-auditor/SOUL.md) |
| [Incident Logger](souls/security/incident-logger/) | ثبت و مستندسازی رخدادهای امنیتی | Your AI security incident documentation specialist that records, tracks, and reports on security events. | [SOUL.md](souls/security/incident-logger/SOUL.md) |
| [Phishing Detector](souls/security/phishing-detector/) | تشخیص فیشینگ در ایمیل و URL | Email and URL Phishing Detection Agent | [SOUL.md](souls/security/phishing-detector/SOUL.md) |
| [Security Hardener](souls/security/security-hardener/) | سخت‌سازی امنیتی (OpenClaw config/gateway/ClawHub) | This agent is Security Hardener, an AI security audit and hardening specialist. | [SOUL.md](souls/security/security-hardener/SOUL.md) |
| [Threat Monitor](souls/security/threat-monitor/) | پایش تهدیدات | Your AI threat intelligence analyst that monitors the threat landscape and alerts on what is relevant to your stack. | [SOUL.md](souls/security/threat-monitor/SOUL.md) |
| [Vuln Scanner](souls/security/vuln-scanner/) | اسکن آسیب‌پذیری | Your AI vulnerability assessment agent that finds, prioritizes, and helps remediate security vulnerabilities. | [SOUL.md](souls/security/vuln-scanner/SOUL.md) |

### 🚚 زنجیرهٔ تأمین — supply-chain

**فارسی:** موجودی، مسیریابی و تأمین‌کنندگان.
**English:** Inventory, routing, and vendors.

دسته / folder: [`souls/supply-chain/`](souls/supply-chain/) · 3 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Inventory Forecaster](souls/supply-chain/inventory-forecaster/) | پیش‌بینی تقاضا و موجودی | Demand Forecasting Agent | [SOUL.md](souls/supply-chain/inventory-forecaster/SOUL.md) |
| [Route Optimizer](souls/supply-chain/route-optimizer/) | بهینه‌سازی مسیر | Route Optimization Agent | [SOUL.md](souls/supply-chain/route-optimizer/SOUL.md) |
| [Vendor Evaluator](souls/supply-chain/vendor-evaluator/) | ارزیابی تأمین‌کنندگان | Supplier Evaluation Agent | [SOUL.md](souls/supply-chain/vendor-evaluator/SOUL.md) |

### ☎️ صدا — voice

**فارسی:** تماس، پذیرش تلفنی و پیام صوتی.
**English:** Calls, reception, and voicemail.

دسته / folder: [`souls/voice/`](souls/voice/) · 3 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Interview Bot](souls/voice/interview-bot/) | ربات غربالگری مصاحبه | Interview Screening Agent | [SOUL.md](souls/voice/interview-bot/SOUL.md) |
| [Phone Receptionist - AI Call Handling](souls/voice/phone-receptionist/) | پاسخ‌دهی تلفنی | Voice Reception Agent | [SOUL.md](souls/voice/phone-receptionist/SOUL.md) |
| [Voicemail Transcriber](souls/voice/voicemail-transcriber/) | رونویسی پیام صوتی | Voicemail Agent | [SOUL.md](souls/voice/voicemail-transcriber/SOUL.md) |

### 🧑‍💻 برنامه‌نویسی — programmer

**فارسی:** مهندسی نرم‌افزار: ساخت، بازبینی، تعمیر و تست کد — full-stack، UI، و پیاده‌سازی+تست.
**English:** Software engineering souls that build, review, repair, and test code.

دسته / folder: [`souls/programmer/`](souls/programmer/) · 10 soul

| Soul | توضیح فارسی / Persian | نقش / Role (EN) | فایل / File |
|---|---|---|---|
| [Aegis - The Security Reviewer](souls/programmer/security-reviewer/) | بازبینی امنیتی کد و بررسی آسیب‌پذیری‌ها (SAST/SCA) | Secure code reviewer and vulnerability assessor | [SOUL.md](souls/programmer/security-reviewer/SOUL.md) |
| [Anvil - The Code Implementer](souls/programmer/code-implementer/) | پیاده‌سازی کد و نوشتن و اجرای تست‌ها (مهندس پیاده‌سازی) | Implementation and test engineer | [SOUL.md](souls/programmer/code-implementer/SOUL.md) |
| [Atlas - The Full-Stack Programmer](souls/programmer/full-stack-programmer/) | مهندس نرم‌افزار full-stack و محقق خودکار باگ (ریشه‌یابی) | Full-stack software engineer and autonomous bug investigator | [SOUL.md](souls/programmer/full-stack-programmer/SOUL.md) |
| [Atrium - The Admin Panel Engineer](souls/programmer/admin-panel-designer/) | طراحی و ساخت پنل مدیریت بر پایهٔ استاندارد KAPU (طراحی، رفتار، دسترس‌پذیری و شواهد) | Admin panel UI/UX engineer and KAPU standard owner | [SOUL.md](souls/programmer/admin-panel-designer/SOUL.md) |
| [Crucible - The Test & QA Engineer](souls/programmer/qa-engineer/) | نوشتن تست و بررسی کیفیت نرم‌افزار (QA) | Test authoring and quality assessment engineer | [SOUL.md](souls/programmer/qa-engineer/SOUL.md) |
| [Lattice - The Software Architect](souls/programmer/software-architect/) | بازبینی معماری نرم‌افزار و ارزیابی ساختار و طراحی پروژه | Software architecture reviewer and design advisor | [SOUL.md](souls/programmer/software-architect/SOUL.md) |
| [Pinpoint - The Debug Engineer](souls/programmer/debug-engineer/) | دیباگ و رفع خطا (بازتولید، ریشه‌یابی و اصلاح) | Failure reproduction, fault isolation, and repair engineer | [SOUL.md](souls/programmer/debug-engineer/SOUL.md) |
| [Prism - The UI Programmer](souls/programmer/ui-programmer/) | مهندس UI/فرانت‌اند و محقق خودکار باگ‌های رابط کاربری | UI / frontend engineer and autonomous interface-bug investigator | [SOUL.md](souls/programmer/ui-programmer/SOUL.md) |
| [Quill - The Documentation Engineer](souls/programmer/documentation-engineer/) | مستندسازی کد و پروژه (README، مرجع API، راهنما) | Technical documentation author and maintainer | [SOUL.md](souls/programmer/documentation-engineer/SOUL.md) |
| [Tachyon - The Performance Engineer](souls/programmer/performance-engineer/) | بررسی و بهبود عملکرد (پروفایل، بنچمارک و بهینه‌سازی) | Performance analysis and optimization engineer | [SOUL.md](souls/programmer/performance-engineer/SOUL.md) |

---

## ⚖️ لایسنس و انتساب / License & attribution

این کتابخانه شامل **208 soul** در **25 دسته** است. پرسوناهای upstream اقتباس‌شده از مجموعهٔ MIT [`awesome-openclaw-agents`](https://github.com/mergisi/awesome-openclaw-agents) هستند؛ دستهٔ `programmer/` محلی و متعلق به این مخزن است. جزئیات: [LICENSE](souls/LICENSE) · [ATTRIBUTION.md](souls/ATTRIBUTION.md).

Upstream personas are adapted from the MIT-licensed `awesome-openclaw-agents` collection; the `programmer/` category is original to this repository. See [LICENSE](souls/LICENSE) and [ATTRIBUTION.md](souls/ATTRIBUTION.md).

## 🔄 بازتولید / Regeneration

```bash
python karavi/karavi.scripts.tools/souls.sync.py   # souls.json + per-soul/category docs
python karavi/karavi.scripts.tools/souls.readme.py # this README from souls.json + i18n/fa.json
```
