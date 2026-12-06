<p align="center"><img src="../Images/GitHub-Assets/MES-Divider.svg" width="100%" alt="MES Divider"></p>

# Forma Documentation
<p align="center"><img src="../Images/GitHub-Assets/MES-Hero-Banner.svg" width="100%" alt="Forma documentation"></p>

**Documentation hub for Forma v0.4.5** — a headless, Rust-based polyhedral modeling engine for developers, automation, and AI-assisted engineering workflows.

[Repository](../) · [Persian documentation](fa/README.md) · [Research](../research/README.md) · [Benchmarks](../bench/README.md) · [Contributing](../contribute/README.md)

<div dir="rtl" align="right">

# مرکز مستندات Forma

این پوشه نقطه شروع مستندات فنی پروژه Forma است؛ یک موتور مدل‌سازی سه‌بعدی مبتنی بر Rust که برای اجرای Headless، ابزارهای توسعه، اتوماسیون، CI و گردش‌کارهای مبتنی بر عامل‌های هوش مصنوعی طراحی شده است.

مستندات این بخش از راه‌اندازی و آموزش اولیه تا مرجع CLI، زبان Forma-Pipe، API، معماری داخلی و روش استقرار را پوشش می‌دهد. برای مطالعه فارسی، از [راهنمای فارسی](fa/README.md) استفاده کنید.

## ۱. انتخاب مسیر مناسب

| نیاز شما | مستند پیشنهادی |
|---|---|
| راه‌اندازی Forma توسط عامل برنامه‌نویس | [راهنمای Agent Setup](agent-setup.md) |
| ساخت نخستین قطعه سه‌بعدی | [آموزش First Part](tutorials/first-part.md) |
| اتصال Codex، Claude Code، Cursor یا سایر Agentها | [اتصال AI Agent از طریق MCP](how-to/connect-ai-agents.md) |
| استفاده از WASM در Node.js، مرورگر و Edge | [راهنمای Embed WASM/JS](how-to/embed-wasm-js.md) |
| استقرار HTTP، Docker و محیط‌های ابری | [راهنمای Deployment](how-to/deploy-http-server.md) |
| کار با واحدها و مش‌های موجود | [پردازش واحدها و Mesh](how-to/units-and-mesh-processing.md) |
| مشاهده گزینه‌ها و کدهای خروج CLI | [مرجع CLI](reference/cli.md) |
| دستور زبان، واحدها و فرمت‌ها | [مرجع Forma-Pipe و Formats](reference/language-and-formats.md) |
| ساختار ابزارهای MCP و API | [مرجع API](reference/apis.md) |
| شناخت فلسفه و معماری موتور | [Why Forma](explanation/why-forma.md) و [Architecture](explanation/architecture.md) |

## ۲. نقشه معماری

```mermaid
flowchart LR
  A[AI Agent / CLI] --> B[Native CLI + MCP]
  C[JavaScript / Browser / Edge] --> D[forma-3d WASM]
  E[HTTP Client] --> F[Optional HTTP Server]
  B --> G[Forma Language]
  D --> G
  F --> G
  G --> H[Pure Rust Geometry Core]
  H --> I[GLB / STEP / 3MF / STL / OBJ]
  H --> J[PNG Preview / SVG Drawing]
```

Forma از چند سطح دسترسی استفاده می‌کند، اما پردازش هندسه در هسته Rust انجام می‌شود. بسته WASM، CLI، MCP و سرویس HTTP رابط‌های متفاوتی برای دسترسی به قابلیت‌های موتور هستند؛ فعال بودن هر رابط به فایل‌ها و تنظیمات همان شاخه بستگی دارد.

## ۳. فهرست مستندات

### آموزش‌ها (Tutorials)

- [ساخت نخستین قطعه](tutorials/first-part.md) — تعریف واحد، ساخت هندسه، ارزیابی و خروجی گرفتن.
- [نمایش نمونه‌ها](showcase.html) — صفحه Showcase تعاملی موجود در مخزن.

### راهنماهای عملی (How-to)

- [اتصال عامل‌های هوش مصنوعی](how-to/connect-ai-agents.md)
- [جاسازی WASM و JavaScript](how-to/embed-wasm-js.md)
- [استقرار HTTP و Docker](how-to/deploy-http-server.md)
- [کار با واحدها و پردازش Mesh](how-to/units-and-mesh-processing.md)
- [گردش‌کار MES برای طراحی محفظه و قطعات الکترونیکی با Forma و AI](fa/how-to/ai-workflow.md)

### مراجع فنی (Reference)

- [CLI](reference/cli.md)
- [زبان، واحدها و فرمت‌ها](reference/language-and-formats.md)
- [MCP، JavaScript/TypeScript و HTTP API](reference/apis.md)

### توضیحات معماری (Explanation)

- [چرا Forma؟](explanation/why-forma.md)
- [معماری داخلی](explanation/architecture.md)

## ۴. ورودی‌های ویژه برای عامل‌های برنامه‌نویس

فایل‌های زیر در ریشه مخزن، دستورالعمل‌های تکمیلی برای Agentها فراهم می‌کنند:

- [`agent-setup.md`](agent-setup.md) — گردش‌کار راه‌اندازی و بررسی مرحله‌ای.
- [`SKILL.md`](../SKILL.md) — دستورالعمل مهارتی و Recipeهای Forma-Pipe.
- [`AGENTS.md`](../AGENTS.md) — قواعد کار عامل‌های برنامه‌نویس در مخزن.
- [`llms.txt`](../llms.txt) — راهنمای فشرده قابل استفاده برای مدل‌های زبانی.
- [Grammar / GBNF](../grammar/forma_pipe.gbnf) — دستور زبان رسمی برای Decoding محدودشده.

## ۵. توسعه و مشارکت

- [راهنمای مشارکت](../CONTRIBUTING.md) — قواعد توسعه، محدودیت‌های اندازه و آزمون.
- [نقشه راه](../ROADMAP.md) — وضعیت قابلیت‌ها و Milestoneها.
- [Blueprintهای توسعه](../contribute/README.md) — طرح افزونه‌ها و قابلیت‌های پیشنهادی.
- [پژوهش و RAG](../research/README.md) — داده‌های پژوهشی، Schemaها و بازیابی دانش.
- [آزمون و Benchmark](../bench/README.md) — سنجش مستقل هندسه، کیفیت و عملکرد.

## ۶. گزارش‌ها و سوابق فنی

گزارش‌های زیر سوابق تحلیل و ارزیابی هستند. نتایج تاریخی را با وضعیت کد فعلی یکسان فرض نکنید؛ تاریخ، Commit و محیط آزمون هر گزارش را بررسی کنید.

- [گزارش Extended Benchmark](EXTENDED_BENCHMARK_REPORT.md)
- [گزارش Independent Verification](VERIFICATION_REPORT.md)
- [ممیزی معماری Blender 5.3](PHASE1_ARCHITECTURE_AUDIT.md)
- [گزارش Baseline اجرای Headless](PHASE1_BASELINE_REPORT.md)
- [آزمون Ablation زبان](PHASE2_LANGUAGE_ABLATION.md)
- [گزارش Autoresearch Hill-Climb](AUTORESEARCH_HILLCLIMB.md)

## ۷. مستندات فارسی

مجموعه فارسی در [docs/fa/README.md](fa/README.md) قرار دارد. علاوه بر راهنمای راه‌اندازی Agent و مستندات پایه، [گردش‌کار MES برای طراحی قطعات و محفظه‌های الکترونیکی](fa/how-to/ai-workflow.md) نیز به آن افزوده شده است. این راهنما یک روش پیشنهادی برای مدل‌سازی و بازبینی مهندسی ارائه می‌کند و تأیید تولید صنعتی محسوب نمی‌شود. در صورت تفاوت میان ترجمه و رفتار واقعی نرم‌افزار، خروجی نسخه نصب‌شده و مرجع کد همان شاخه ملاک است.

## ۸. اصول استفاده مهندسی

- واحد اندازه‌گیری را صریحاً تعیین کنید؛ برای قطعات مکانیکی معمولاً `units("mm")` مناسب است.
- برای هندسه‌های حساس، ارزیابی Strict و بررسی مش را اجرا کنید.
- خروجی Mesh به‌تنهایی تضمین‌کننده تلرانس، استحکام، آب‌بندی یا قابلیت تولید نیست.
- در اسمبلی چندبخشی، خروجی Scene کامل را صریحاً درخواست کنید.
- فایل‌های تولیدشده را در نرم‌افزار CAD/CAM مقصد بازبینی کنید.

## تصاویر و دیاگرام‌های راهنما

<p align="center"><img src="../Images/GitHub-Assets/MES-Section-Header.svg" width="100%" alt="MES section header"></p>

**پیش‌نمایش نمونه‌های تولیدشده با موتور Forma**

![پیش‌نمایش محفظه الکترونیکی](../Images/Examples/enclosure/enclosure.png)

[راهنمای مدل محفظه](../examples/mes-electronics-enclosure/README.md)

![پیش‌نمایش صفحه نصب](../Images/Examples/mounting-plate/mounting-plate.png)

[راهنمای مدل صفحه نصب](../examples/mes-mounting-plate/README.md)

## تهیه و تدوین

**معمار الکترونیک صنعت | MEMAR ELECTRONIC SANAT (MES)**  
همراه شما در مسیر طراحی و ساخت مدارهای مطمئن

- GitHub: [MEMAR-ELECTRONIC-SANAT](https://github.com/MEMAR-ELECTRONIC-SANAT)
- Telegram: [@Memar_Electronic](https://t.me/Memar_Electronic)
- Instagram: [Memar.Electronic](https://www.instagram.com/Memar.Electronic)
- Email: [Memari.h@gmail.com](mailto:Memari.h@gmail.com)

</div>

---

# English Documentation

## 1. Overview

This directory is the technical documentation hub for Forma. It covers installation, first models, the Forma-Pipe language, CLI usage, MCP integration, JavaScript/WASM embedding, deployment, architecture, and engineering limitations.

For Persian-language material, see the [Persian documentation index](fa/README.md).

## 2. Choose a starting point

| Goal | Start here |
|---|---|
| Agent-driven installation and verification | [Agent setup runbook](agent-setup.md) |
| Build your first 3D part | [First-part tutorial](tutorials/first-part.md) |
| Connect Codex, Claude Code, Cursor, or another agent | [Connect AI agents](how-to/connect-ai-agents.md) |
| Embed WASM in Node.js, browsers, or Edge | [WASM/JS integration](how-to/embed-wasm-js.md) |
| Deploy the optional HTTP service | [HTTP and Docker deployment](how-to/deploy-http-server.md) |
| Work with units and existing meshes | [Units and mesh processing](how-to/units-and-mesh-processing.md) |
| Look up CLI options | [CLI reference](reference/cli.md) |
| Look up language and export formats | [Language and formats](reference/language-and-formats.md) |
| Look up MCP and programming APIs | [API reference](reference/apis.md) |
| Understand the design and internal architecture | [Why Forma](explanation/why-forma.md) and [Architecture](explanation/architecture.md) |

## 3. Runtime architecture

```mermaid
flowchart LR
  A[AI Agent / CLI] --> B[Native CLI + MCP]
  C[JavaScript / Browser / Edge] --> D[forma-3d WASM]
  E[HTTP Client] --> F[Optional HTTP Server]
  B --> G[Forma Language]
  D --> G
  F --> G
  G --> H[Pure Rust Geometry Core]
  H --> I[GLB / STEP / 3MF / STL / OBJ]
  H --> J[PNG Preview / SVG Drawing]
```

The native CLI, MCP server, WASM package, and optional HTTP service are distinct access surfaces over the Forma language and geometry core. Confirm that a particular surface is present and enabled in the branch you are using.

## 4. Documentation map

- **Tutorials:** [First part](tutorials/first-part.md), [HTML showcase](showcase.html).
- **How-to:** [AI agents and MCP](how-to/connect-ai-agents.md), [WASM/JS embedding](how-to/embed-wasm-js.md), [HTTP/Docker deployment](how-to/deploy-http-server.md), [units and mesh processing](how-to/units-and-mesh-processing.md).
- **Reference:** [CLI](reference/cli.md), [language and formats](reference/language-and-formats.md), [MCP and APIs](reference/apis.md).
- **Explanation:** [Why Forma](explanation/why-forma.md), [Architecture](explanation/architecture.md).

## 5. Agent entry points

- [Agent setup](agent-setup.md)
- [Repository skill](../SKILL.md)
- [Agent instructions](../AGENTS.md)
- [LLM-oriented index](../llms.txt)
- [Forma-Pipe GBNF grammar](../grammar/forma_pipe.gbnf)

## 6. Development resources

- [Contributing guide](../CONTRIBUTING.md)
- [Roadmap](../ROADMAP.md)
- [Contribution blueprints](../contribute/README.md)
- [Research and RAG knowledge base](../research/README.md)
- [Benchmark and verification suite](../bench/README.md)

## 7. Historical reports

- [Extended benchmark report](EXTENDED_BENCHMARK_REPORT.md)
- [Independent verification report](VERIFICATION_REPORT.md)
- [Blender architecture audit](PHASE1_ARCHITECTURE_AUDIT.md)
- [Headless baseline report](PHASE1_BASELINE_REPORT.md)
- [Language ablation report](PHASE2_LANGUAGE_ABLATION.md)
- [Autoresearch hill-climb log](AUTORESEARCH_HILLCLIMB.md)

Historical measurements are not automatically representative of the current revision. Check the report date, commit, configuration, and test environment before comparing results.

## 8. Engineering notes

- Set units explicitly, for example `units("mm")`.
- Use strict evaluation and mesh inspection for geometry-sensitive work.
- Mesh validity does not certify dimensional tolerance, strength, sealing, or manufacturability.
- Request full-scene export for multi-part assemblies.
- Inspect exported files in the downstream CAD/CAM system before production.

## Images and diagrams

<p align="center"><img src="../Images/GitHub-Assets/MES-Section-Header.svg" width="100%" alt="MES section header"></p>

**Forma-generated example previews**

![Electronic enclosure preview](../Images/Examples/enclosure/enclosure.png)

[Electronic enclosure model guide](../examples/mes-electronics-enclosure/README.md)

![Mounting plate preview](../Images/Examples/mounting-plate/mounting-plate.png)

[Mounting plate model guide](../examples/mes-mounting-plate/README.md)

## Prepared and maintained by

**Memar Electronic Sanat (MES)**  
*Your partner on the path to designing and building reliable circuits.*

- GitHub: [MEMAR-ELECTRONIC-SANAT](https://github.com/MEMAR-ELECTRONIC-SANAT)
- Telegram: [@Memar_Electronic](https://t.me/Memar_Electronic)
- Instagram: [Memar.Electronic](https://www.instagram.com/Memar.Electronic)
- Email: [Memari.h@gmail.com](mailto:Memari.h@gmail.com)

<p align="center"><img src="../Images/GitHub-Assets/MES_Animated_Logo_640x480.svg" width="150" alt="MES Animated Logo"></p>
