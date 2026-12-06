<p align="center"><img src="../Images/GitHub-Assets/MES-Divider.svg" width="100%" alt="MES Divider"></p>

# Forma Research Knowledge Base & RAG
<p align="center"><img src="../Images/GitHub-Assets/MES-Hero-Banner.svg" width="100%" alt="MES research knowledge base"></p>

**MES Research workspace** — structured evidence for 3D printing, mesh processing, printer ecosystems, agentic CAD, and the optional `forma-print` direction.

[Repository](../) · [Documentation](../docs/README.md) · [Benchmark suite](../bench/README.md) · [Contribution blueprints](../contribute/README.md)

<div dir="rtl" align="right">

# پایگاه دانش پژوهشی و سامانه RAG پروژه Forma

این پوشه یک فضای پژوهشی مستقل برای گردآوری، ساختاردهی، اعتبارسنجی و بازیابی اطلاعات فنی مرتبط با پردازش مش‌های سه‌بعدی، چاپ سه‌بعدی، سازندگان چاپگرها، ابزارهای CAD مبتنی بر هوش مصنوعی و مسیر توسعه افزونه اختیاری `forma-print` است.

هدف این بخش، تبدیل منابع پراکنده به داده‌های قابل جست‌وجو و قابل ارزیابی است؛ نه افزودن وابستگی یا بار اضافی به هسته اصلی Forma.

## ۱. معماری و مرزبندی

- **جداسازی از هسته:** پوشه `research/` خارج از اعضای Workspace اصلی Cargo و فهرست فایل‌های بسته npm نگه داشته می‌شود. در نتیجه ابزارهای پژوهشی و پایگاه داده RAG بخشی از باینری اصلی یا بسته انتشار نیستند.
- **اجرای محلی و آفلاین:** اسکریپت‌های ساخت و جست‌وجوی RAG از کتابخانه استاندارد Python استفاده می‌کنند و برای بازیابی محلی به API یا کلید سرویس خارجی نیاز ندارند.
- **داده متنی ساخت‌یافته:** منابع در قالب JSONL و گزارش‌های Markdown نگهداری می‌شوند؛ فایل SQLite خروجیِ قابل بازسازی است.
- **اعتبارسنجی:** Schemaها، شناسه‌ها، ارجاعات، یکپارچگی پایگاه داده، محتوای رکوردها و جداسازی از بسته اصلی بررسی می‌شوند.

## ۲. ساختار پوشه‌ها

| مسیر | کاربرد |
|---|---|
| `corpus/` | مجموعه رکوردهای نرم‌افزارها، سازندگان و مقالات |
| `schemas/` | قراردادهای JSON Schema برای رکوردها و قطعه‌های RAG |
| `reports/` | گزارش‌های بررسی معماری و منابع اولیه |
| `analysis/` | تحلیل توجیه فنی و کارایی |
| `rag/` | سازنده پایگاه SQLite و موتور بازیابی |
| `scripts/` | اعتبارسنجی پایگاه دانش و بنچمارک کارایی |

```text
research/
├── analysis/
│   └── efficiency_justification.md
├── corpus/
│   ├── software.jsonl
│   ├── manufacturers.jsonl
│   └── papers.jsonl
├── rag/
│   ├── build_rag.py
│   ├── query_rag.py
│   └── forma_print_kb.sqlite
├── reports/
│   └── nurb_inspection.md
├── schemas/
│   ├── software.schema.json
│   ├── manufacturers.schema.json
│   ├── papers.schema.json
│   └── rag_chunks.schema.json
└── scripts/
    ├── validate_kb.py
    └── bench_efficiency.py
```

## ۳. جریان داده و بازیابی

```mermaid
flowchart TD
  A[منابع و ارجاعات فنی] --> B[رکوردهای JSONL]
  B --> C[اعتبارسنجی Schema و داده]
  C --> D[قطعه‌بندی و نرمال‌سازی]
  D --> E[SQLite FTS5 + TF-IDF]
  E --> F[جست‌وجوی CLI یا Python API]
  F --> G[نتایج همراه شناسه و منبع]
  C --> H[گزارش اعتبارسنجی]
```

## ۴. محتوای مجموعه داده

بر اساس مستندات فعلی مخزن، مجموعه شامل سه دسته اصلی است:

| فایل | رکورد | حوزه |
|---|---:|---|
| `software.jsonl` | 59 | ابزارهای چاپ سه‌بعدی، تعمیر مش، مدیریت چاپگر، CAD برنامه‌پذیر و ابزارهای Agent |
| `manufacturers.jsonl` | 22 | سازندگان چاپگر، پروتکل‌ها، حالت‌های اتصال، پایش و کدهای خطا |
| `papers.jsonl` | 49 | پژوهش‌های دانشگاهی درباره بهینه‌سازی مش و قابلیت چاپ |

گزارش `nurb_inspection.md` نیز یک بررسی معماری تکمیلی است. تعداد رکوردها و حجم پایگاه داده ممکن است با به‌روزرسانی Corpus تغییر کند؛ بنابراین برای اعداد قطعی هر نسخه، خروجی ابزار اعتبارسنجی و Manifest پایگاه داده را ملاک قرار دهید.

## ۵. پیش‌نیازها

- Python 3
- برای اجرای عادی ابزارهای RAG، وابستگی خارجی Python لازم نیست.
- برای اعتبارسنجی کامل، در صورت نصب نبودن `jsonschema` از مسیر جایگزین استاندارد کتابخانه استفاده کنید.
- برای بنچمارک، فقط در صورت نیاز ابزارهای اضافی ذکرشده در اسکریپت را نصب کنید.

## ۶. بازسازی پایگاه RAG

از ریشه مخزن اجرا کنید:

```bash
python3 research/rag/build_rag.py
```

گزینه‌های اصلی:

- `--db <path>` — تعیین مسیر پایگاه داده خروجی.
- `--emit-chunks-jsonl` — تولید فایل JSONL قطعه‌ها به‌صورت اختیاری.
- `--chunks-jsonl <path>` — تعیین مسیر خروجی قطعه‌ها.
- `--check-size-mb <float>` — تعیین سقف اندازه پایگاه داده.
- `--quiet` — کاهش خروجی متنی.

ساخت پایگاه باید به‌صورت اتمیک انجام شود؛ فایل موقت پس از ساخت، بررسی یکپارچگی و کنترل اندازه جایگزین فایل مقصد می‌شود. برای اطمینان از تکرارپذیری، خروجی چند بار ساخت را با SHA-256 مقایسه کنید.

## ۷. جست‌وجوی دانش

نمونه‌های زیر از ریشه مخزن اجرا می‌شوند:

```bash
# جست‌وجوی کد خطای دقیق
python3 research/rag/query_rag.py --query "HMS_0700-0100-0002-0002" --domain manufacturer --top-k 3

# جست‌وجوی پروتکل و فناوری
python3 research/rag/query_rag.py --query "WebSocket file upload" --tech msla --protocol sdcp --json

# جست‌وجو در مقالات
python3 research/rag/query_rag.py --query "overhang support bridging" --domain paper --top-k 3

# جست‌وجو در گزارش معماری
python3 research/rag/query_rag.py --query "checks.py probe.py" --domain report --top-k 3
```

فیلترهای موجود در نسخه فعلی شامل دامنه‌های `software`، `manufacturer`، `paper` و `report` و فیلترهای مرتبط با فناوری، سازنده، پروتکل، دسته‌بندی و پیشوند کد خطا هستند. برای فهرست کامل گزینه‌ها از دستور زیر استفاده کنید:

```bash
python3 research/rag/query_rag.py --help
```

### استفاده از Python API

```python
from research.rag.query_rag import query_kb

response = query_kb(
    "Bambu Lab MQTTS FTPS",
    domain="manufacturer",
    tech="fdm",
    top_k=3,
)

for hit in response["results"]:
    print(hit["entity_id"], hit["score"], hit["source_url"])
```

امتیازدهی ترکیبی از بازیابی متنی BM25 و شباهت TF-IDF استفاده می‌کند. امتیاز بالا به معنی اثبات صحت مهندسی پاسخ نیست؛ نتیجه باید با منبع اصلی و نسخه نرم‌افزار یا سخت‌افزار تطبیق داده شود.

## ۸. اعتبارسنجی و کنترل کیفیت

```bash
# اجرای اعتبارسنجی
python3 research/scripts/validate_kb.py

# خروجی ساخت‌یافته
python3 research/scripts/validate_kb.py --json

# اجرای مسیر استاندارد کتابخانه Python
python3 research/scripts/validate_kb.py --stdlib-only --json

# بازسازی RAG و اجرای کنترل‌های مرتبط
python3 research/scripts/validate_kb.py --rebuild-rag
```

کنترل‌ها شامل موارد زیر هستند:

1. خوانایی و اعتبار Schemaها.
2. صحت ساختار رکوردها، شناسه‌های یکتا و ارجاعات.
3. اسکن فایل‌های متنی برای الگوهای احتمالی Secret؛ متن محرمانه نباید در خروجی چاپ شود.
4. بررسی SQLite، Manifest، Hash قطعه‌ها و محدودیت‌های جداسازی از بسته اصلی.
5. اجرای مجموعه پرس‌وجوهای نمونه و حالت‌های مرزی مانند ورودی خالی، علائم نگارشی و کدهای خطا.

## ۹. تحلیل کارایی

گزارش [توجیه فنی و کارایی](analysis/efficiency_justification.md) مزایا و مرزهای استفاده از پایگاه دانش ساخت‌یافته را در برابر پاسخ‌گویی صرفاً مبتنی بر حدس مدل زبانی بررسی می‌کند.

برای اجرای سنجش:

```bash
python3 research/scripts/bench_efficiency.py --json
```

این سنجش، هزینه ذخیره‌سازی، اندازه داده، زمان بازیابی و برخی هزینه‌های مرتبط با ابزارهای MCP را بررسی می‌کند. نتایج باید همراه با نسخه کد، محیط اجرا و تنظیمات ثبت شوند.

## ۱۰. امنیت و نگهداری

- فایل‌های `.env` و `.env.*` نباید خوانده، منتشر یا Commit شوند.
- کلیدهای API را در Corpus، گزارش‌ها، Notebookها یا خروجی بنچمارک قرار ندهید.
- اطلاعات سازنده یا پروتکل‌های مستندنشده را حدس نزنید؛ وضعیت نامشخص باید صریحاً ثبت شود.
- پیش از افزودن رکورد جدید، منبع اولیه، تاریخ دسترسی، شناسه پایدار و Schema مربوطه را بررسی کنید.
- فایل SQLite را از روی داده‌های متنی بازسازی کنید؛ تغییر دستی پایگاه داده توصیه نمی‌شود.

## ۱۱. ارتباط با Forma و افزونه چاپ سه‌بعدی

این پایگاه دانش یک ابزار پژوهشی و پشتیبان تصمیم‌گیری برای مسیر توسعه `forma-print` است. این بخش جایگزین هندسه‌سنجی قطعی، آزمون فیزیکی، بررسی سازگاری چاپگر یا تأیید استانداردهای تولید نیست.

## تصاویر و دیاگرام‌های راهنما

<p align="center"><img src="../Images/GitHub-Assets/MES-Section-Header.svg" width="100%" alt="MES section header"></p>

- [ساختار Corpus و Schemaها](../research/)
- [تحلیل کارایی](analysis/efficiency_justification.md)
- [مستندات اصلی Forma](../docs/README.md)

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

## 1. Purpose

The `research/` directory is an isolated research workspace for structured evidence related to 3D printing, mesh processing, printer ecosystems, agentic CAD, and the optional `forma-print` direction. It converts source material into validated records and a locally searchable knowledge base.

It is not part of the production runtime and should not add dependencies or payload to the core CLI, WASM, MCP server, or npm package.

## 2. Architecture and repository layout

- **Workspace isolation:** research assets remain outside the core Cargo workspace members and npm package file set.
- **Offline retrieval:** the RAG builder and query tool use Python standard-library components for local operation.
- **Structured source data:** JSONL corpora, JSON Schemas, Markdown reports, and a rebuildable SQLite index.
- **Quality gates:** schema validation, corpus invariants, secret-pattern scanning, database integrity, repository isolation, and retrieval edge cases.

| Directory | Responsibility |
|---|---|
| `corpus/` | Software, manufacturer, and academic-paper records |
| `schemas/` | JSON Schema contracts |
| `reports/` | Primary-source inspection reports |
| `analysis/` | Efficiency and architectural justification |
| `rag/` | SQLite FTS5/TF-IDF builder and query API |
| `scripts/` | Validation and efficiency benchmarks |

```mermaid
flowchart TD
  A[Technical sources] --> B[JSONL records]
  B --> C[Schema and data validation]
  C --> D[Normalization and chunking]
  D --> E[SQLite FTS5 + TF-IDF]
  E --> F[CLI / Python retrieval]
  F --> G[Ranked results with source IDs]
  C --> H[Validation report]
```

## 3. Current corpus

The repository documentation currently describes:

| Corpus | Records | Scope |
|---|---:|---|
| `software.jsonl` | 59 | Slicers, mesh tools, printer management, programmable CAD, and agentic tools |
| `manufacturers.jsonl` | 22 | Printer vendors, protocols, connectivity, monitoring, and fault codes |
| `papers.jsonl` | 49 | Mesh optimization and printability research |

The NURB architecture inspection is maintained separately in `reports/`. Counts can change; use the current validator and database manifest as the authoritative version-specific record.

## 4. Requirements

- Python 3.
- No third-party Python package is required for the standard RAG build and query path.
- The validator can use `jsonschema` when available and provides a standard-library mode.
- Additional benchmark dependencies are optional and should be installed only when running the corresponding benchmark.

## 5. Build the knowledge base

Run from the repository root:

```bash
python3 research/rag/build_rag.py
```

Useful options include `--db`, `--emit-chunks-jsonl`, `--chunks-jsonl`, `--check-size-mb`, and `--quiet`. The builder is designed to write atomically, run SQLite integrity checks, and enforce a configurable size limit. Compare SHA-256 hashes across repeated builds when testing deterministic output.

## 6. Query the index

```bash
python3 research/rag/query_rag.py --query "HMS_0700-0100-0002-0002" --domain manufacturer --top-k 3
python3 research/rag/query_rag.py --query "WebSocket file upload" --tech msla --protocol sdcp --json
python3 research/rag/query_rag.py --query "overhang support bridging" --domain paper --top-k 3
python3 research/rag/query_rag.py --query "checks.py probe.py" --domain report --top-k 3
```

Available domains are `software`, `manufacturer`, `paper`, and `report`. Additional filters cover technology, manufacturer, protocol, category, and fault-code prefix. Run `--help` for the exact options supported by the checked-out revision.

### Python API

```python
from research.rag.query_rag import query_kb

response = query_kb(
    "Bambu Lab MQTTS FTPS",
    domain="manufacturer",
    tech="fdm",
    top_k=3,
)
for hit in response["results"]:
    print(hit["entity_id"], hit["score"], hit["source_url"])
```

Retrieval combines BM25-style full-text ranking and TF-IDF cosine similarity. Ranking is a discovery aid, not proof of engineering correctness. Verify critical claims against primary sources and the applicable hardware/software revision.

## 7. Validation

```bash
python3 research/scripts/validate_kb.py
python3 research/scripts/validate_kb.py --json
python3 research/scripts/validate_kb.py --stdlib-only --json
python3 research/scripts/validate_kb.py --rebuild-rag
```

The validation suite covers schemas, corpus invariants, secret-pattern scanning, SQLite integrity and repository isolation, plus retrieval tests for normal and edge-case queries.

## 8. Efficiency analysis

Read [efficiency_justification.md](analysis/efficiency_justification.md) for the design rationale and boundaries of a local structured knowledge base.

Run:

```bash
python3 research/scripts/bench_efficiency.py --json
```

Record the code revision, environment, dependencies, and benchmark configuration alongside any published results.

## 9. Security and maintenance

- Never commit `.env` files, API keys, access tokens, or private logs.
- Do not infer undocumented vendor protocols or fault-code meanings.
- Add source URLs, stable identifiers, verification state, and schema-compliant fields to new records.
- Rebuild the SQLite index from its source records instead of editing the database manually.
- Treat retrieved content as evidence to inspect, not as an automatic manufacturing approval.

## 10. Relationship to Forma

This knowledge base supports research and planning for the optional `forma-print` direction. It does not replace geometric validation, physical print tests, printer compatibility checks, or standards compliance work.

## Images and diagrams

<p align="center"><img src="../Images/GitHub-Assets/MES-Section-Header.svg" width="100%" alt="MES section header"></p>

- [Research workspace](../research/)
- [Efficiency analysis](analysis/efficiency_justification.md)
- [Forma documentation index](../docs/README.md)

## Prepared and maintained by

**Memar Electronic Sanat (MES)**  
*Your partner on the path to designing and building reliable circuits.*

- GitHub: [MEMAR-ELECTRONIC-SANAT](https://github.com/MEMAR-ELECTRONIC-SANAT)
- Telegram: [@Memar_Electronic](https://t.me/Memar_Electronic)
- Instagram: [Memar.Electronic](https://www.instagram.com/Memar.Electronic)
- Email: [Memari.h@gmail.com](mailto:Memari.h@gmail.com)

<p align="center"><img src="../Images/GitHub-Assets/MES_Animated_Logo_640x480.svg" width="150" alt="MES Animated Logo"></p>
