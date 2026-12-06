<p align="center"><img src="../Images/GitHub-Assets/MES-Divider.svg" width="100%" alt="MES Divider"></p>

# Forma Benchmarks & Verification Suite
<p align="center"><img src="../Images/GitHub-Assets/MES-Hero-Banner.svg" width="100%" alt="Forma benchmark suite"></p>

Independent geometry verification, performance experiments, stress tests, and LLM evaluation harnesses for Forma.

[Repository](../) · [Technical documentation](../docs/README.md) · [Research and RAG](../research/README.md) · [Contribution blueprints](../contribute/README.md)

<div dir="rtl" align="right">

# مجموعه Benchmark و اعتبارسنجی Forma

پوشه `bench/` ابزارهای سنجش و راستی‌آزمایی مستقل پروژه Forma را در خود نگه می‌دارد. هدف آن بررسی کیفیت هندسه تولیدشده، مقایسه خروجی‌ها با Mesh مرجع، سنجش سازگاری قابلیت‌ها، اجرای آزمون‌های تنش و ارزیابی گردش‌کارهای مبتنی بر LLM است.

نتایج این ابزارها باید با ذکر Commit، سیستم‌عامل، نسخه ابزارها، تنظیمات و داده ورودی گزارش شوند. یک نتیجه موفق در یک سناریو به معنی تضمین صحت تمام مدل‌ها یا آمادگی تولید صنعتی نیست.

## ۱. حوزه‌های آزمون

| حوزه | هدف |
|---|---|
| اعتبارسنجی هندسه | بررسی Watertightness، لبه‌های Non-manifold و کیفیت Mesh |
| مقایسه با مرجع | محاسبه فاصله‌های هندسی و معیارهای شباهت |
| آزمون مجموعه وظایف | اجرای مدل‌های مرجع با ابعاد و مشخصات تعریف‌شده |
| آزمون Regression | تشخیص افت کیفیت پس از تغییرات کد |
| آزمون تنش | ارزیابی رفتار در ورودی‌ها و Sceneهای پیچیده |
| ارزیابی LLM | مقایسه روش‌ها و کیفیت تولید دستورهای مدل‌سازی |
| سنجش عملکرد | اندازه‌گیری زمان اجرا و هزینه‌های مرتبط با ابزارها |

## ۲. معماری گردش‌کار آزمون

```mermaid
flowchart TD
  A[Commit / Build Forma] --> B[تعریف وظایف و مدل‌ها]
  B --> C[اجرای Forma]
  C --> D[خروجی Mesh / Scene]
  D --> E[Independent Verifier]
  F[Reference Meshes] --> E
  E --> G[Metrics and diagnostics]
  G --> H[Gate / JSON reports]
  H --> I[Review and regression decision]
```

## ۳. پیش‌نیازها

- Python 3.10 یا جدیدتر.
- بسته‌های Python مورد استفاده در ابزارهای هندسی: `trimesh`، `scipy`، `numpy` و `tiktoken`.
- برای تولید نمودارها، `matplotlib` نیز لازم است.
- باینری‌های کامپایل‌شده Forma؛ از ریشه مخزن اجرا کنید: `cargo build --release`.
- اختیاری: Blender محلی برای برخی مقایسه‌ها و بررسی Import فایل `.blend`. در صورت نیاز مسیر آن را در متغیر `BLENDER_BIN` قرار دهید.
- اختیاری: متغیر `OPENROUTER_API_KEY` برای اسکریپت‌های ارزیابی زنده LLM. برای آزمون‌های آفلاین و هندسی معمولی، کلید API لازم نیست.

نصب بسته‌های موردنیاز:

```bash
python -m pip install trimesh scipy numpy tiktoken matplotlib
```

بسته‌ها و نسخه‌های دقیق را با نیازمندی‌های اسکریپت موردنظر تطبیق دهید؛ همه اسکریپت‌ها الزاماً به تمام این وابستگی‌ها نیاز ندارند.

## ۴. اسکریپت‌های اصلی

| فایل | کاربرد |
|---|---|
| [verify.py](verify.py) | اعتبارسنج مستقل Mesh با معیارهای هندسی و توپولوژیک |
| [tasks.py](tasks.py) | تعریف وظایف مرجع و Generatorهای مدل مرجع |
| [gate_verify.py](gate_verify.py) | دروازه آزمون End-to-End و کنترل‌های کیفی |
| [verify_tier1_parity.py](verify_tier1_parity.py) | بررسی Parity برخی قابلیت‌ها در برابر Blender |
| [stress_matrix_100.py](stress_matrix_100.py) | مجموعه آزمون‌های تنش گسترده |
| [stress_matrix_scenes.py](stress_matrix_scenes.py) | آزمون Sceneهای چندبخشی و پیچیده |
| [eval_baseline.py](eval_baseline.py) | ارزیابی Baseline مدل‌های زبانی |
| [eval_ablation.py](eval_ablation.py) | ارزیابی اثر حذف یا تغییر اجزای روش |
| [eval_matrix.py](eval_matrix.py) | اجرای ماتریس ارزیابی چندمدلی |
| [eval_mcp_ax.py](eval_mcp_ax.py) | آزمون‌های مرتبط با گردش‌کار MCP |
| [autoresearch_runner.py](autoresearch_runner.py) | اجرای گردش‌کار Autoresearch |
| [build_launch_assets.py](build_launch_assets.py) | تولید دارایی‌های مورد استفاده در فرایند Launch |

فایل‌های تاریخی `colab_autoresearch*.py` برای تکرار آزمایش‌های نسخه‌های قبلی نگهداری شده‌اند. Patchهای تعبیه‌شده در آن‌ها نباید بدون بررسی Commit مقصد دوباره روی کد فعلی اعمال شوند.

## ۵. اجرای آزمون‌های پایه

از ریشه مخزن:

```bash
# ساخت نسخه Release
cargo build --release

# اجرای دروازه راستی‌آزمایی
python3 bench/gate_verify.py

# اجرای اعتبارسنج مستقل
python3 bench/verify.py --help

# اجرای بررسی Parity
python3 bench/verify_tier1_parity.py --help
```

ابتدا `--help` هر اسکریپت را بخوانید؛ آرگومان‌های دقیق ممکن است با نسخه‌های مختلف تغییر کنند. اجرای کامل بعضی آزمون‌ها زمان‌بر است و ممکن است به Blender یا داده‌های مرجع نیاز داشته باشد.

## ۶. معیارهای هندسی و تفسیر نتایج

ابزارهای اعتبارسنجی می‌توانند بسته به اسکریپت، مواردی مانند این‌ها را اندازه‌گیری کنند:

- **Watertightness:** بسته بودن سطح مش از نظر توپولوژیک.
- **Non-manifold edges:** لبه‌هایی که همسایگی سطحی معتبر ندارند.
- **Chamfer distance:** فاصله میان دو مجموعه سطح یا نقاط نمونه‌برداری‌شده.
- **Hausdorff percentile:** فاصله بدترین نقاط در صدک انتخاب‌شده.
- **Generalized Winding Number / IoU:** معیارهای مقایسه حجم و هم‌پوشانی.
- **Slicing checks:** بررسی لایه‌های مقطعی و برخی مشکلات چاپ‌پذیری.
- **Import parity:** بررسی باز شدن خروجی در ابزار مرجع مانند Blender.

تفسیر مهندسی:

1. مقایسه فقط وقتی معتبر است که واحد، مقیاس، جهت، مبدأ و روش نمونه‌برداری دو مدل یکسان باشد.
2. معیارهای فاصله به تراکم نقاط و کیفیت Reference Mesh حساس هستند.
3. Watertight بودن به معنی صحت ابعاد، تلرانس یا استحکام قطعه نیست.
4. عبور از آزمون Mesh، جایگزین آزمون فیزیکی، تحلیل تنش، حرارت یا اعتبارسنجی فرایند ساخت نیست.

## ۷. آزمون‌های LLM و دسترسی API

اسکریپت‌های `eval_*` برای مقایسه خروجی مدل‌ها یا روش‌های تولید کد استفاده می‌شوند. برخی حالت‌ها ممکن است به سرویس بیرونی و `OPENROUTER_API_KEY` نیاز داشته باشند.

نکات ایمنی:

- کلید را فقط در Environment Secret محلی یا CI امن تنظیم کنید.
- کلید را در خط فرمان، Notebook، فایل خروجی یا Commit قرار ندهید.
- اجرای آزمون زنده ممکن است هزینه سرویس ایجاد کند.
- Promptها و پاسخ‌ها را از نظر اطلاعات محرمانه بازبینی کنید.
- نتایج مدل‌های زبانی را از نتایج هندسی قطعی جدا گزارش کنید.

## ۸. ثبت و بازتولید نتایج

برای هر اجرای قابل استناد، این اطلاعات را ذخیره کنید:

- Commit SHA و شاخه.
- نسخه Rust/Cargo، Python و وابستگی‌ها.
- سیستم‌عامل، CPU و در صورت استفاده GPU/Blender.
- فرمان کامل اجرا و آرگومان‌ها.
- ورودی‌ها، Reference Meshها و Hash آن‌ها.
- خروجی خام JSON/CSV و گزارش خطا.
- زمان شروع، مدت اجرا و وضعیت Exit Code.

نتایج آرشیوی در `results/` نگهداری می‌شوند و گزارش‌های مرتبط در [docs/](../docs/README.md) قابل دسترسی هستند.

## ۹. اجرای آزمون در CI

برای انتقال آزمون‌ها به CI، ابتدا یک زیرمجموعه سریع و قطعی انتخاب کنید. وابستگی‌های حجیم یا آزمون‌های زنده LLM را به Jobهای جداگانه و اختیاری منتقل کنید. در CI عمومی، از Secretهای محافظت‌شده و محدودیت هزینه استفاده کنید.

پیشنهاد برای تقسیم Jobها:

- **Build:** کامپایل Forma.
- **Fast verification:** آزمون‌های هندسی کوتاه و بدون سرویس خارجی.
- **Regression:** مجموعه وظایف مرجع و مقایسه خروجی.
- **Extended:** آزمون‌های تنش، Blender و ماتریس LLM با اجرای دستی یا زمان‌بندی‌شده.

## ۱۰. منابع مرتبط

- [گزارش Extended Benchmark](../docs/EXTENDED_BENCHMARK_REPORT.md)
- [گزارش Verification](../docs/VERIFICATION_REPORT.md)
- [پژوهش و RAG](../research/README.md)
- [مستندات فنی](../docs/README.md)
- [راهنمای مشارکت](../CONTRIBUTING.md)

## تصاویر و دیاگرام‌های راهنما

<p align="center"><img src="../Images/GitHub-Assets/MES-Section-Header.svg" width="100%" alt="MES section header"></p>

**نمونه‌های هندسی تولیدشده با Forma برای استفاده در بررسی و توسعه آزمون‌ها**

![Electronic enclosure preview](../Images/Examples/enclosure/enclosure.png)

![Mounting plate preview](../Images/Examples/mounting-plate/mounting-plate.png)

این تصاویر، نمونه‌های نمایشی هستند و جایگزین خروجی‌های خام آزمون، Mesh مرجع یا گزارش معیارهای کمی نمی‌شوند.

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

The `bench/` directory contains independent verification tools, geometry comparisons, performance experiments, stress tests, and LLM evaluation harnesses for Forma.

Benchmark results must be reported with the commit, operating system, tool versions, configuration, and input data. Passing one test does not certify all geometries or establish production readiness.

## 2. Test coverage

| Area | Purpose |
|---|---|
| Geometry validation | Watertightness, non-manifold edges, and mesh quality |
| Reference comparison | Geometric distance and similarity metrics |
| Canonical tasks | Repeatable models with defined dimensions and requirements |
| Regression testing | Detect quality changes after code modifications |
| Stress testing | Exercise complex inputs and multi-part scenes |
| LLM evaluation | Compare model-assisted modeling workflows |
| Performance | Measure execution and tool overhead |

## 3. Test pipeline

```mermaid
flowchart TD
  A[Commit / Build Forma] --> B[Tasks and models]
  B --> C[Forma execution]
  C --> D[Mesh / Scene output]
  D --> E[Independent verifier]
  F[Reference meshes] --> E
  E --> G[Metrics and diagnostics]
  G --> H[Gate / JSON reports]
  H --> I[Review and regression decision]
```

## 4. Requirements

- Python 3.10 or later.
- Geometry tooling uses packages such as `trimesh`, `scipy`, `numpy`, and `tiktoken`.
- Install `matplotlib` when chart generation is needed.
- Build the native Forma binaries with `cargo build --release`.
- Optional: a local Blender executable for selected comparison and import checks. Set `BLENDER_BIN` when it is not on `PATH`.
- Optional: `OPENROUTER_API_KEY` for live LLM evaluation scripts. Ordinary offline geometry verification does not require an API key.

Example installation:

```bash
python -m pip install trimesh scipy numpy tiktoken matplotlib
```

Check each script's requirements before installing every optional dependency.

## 5. Main scripts

| Script | Responsibility |
|---|---|
| [verify.py](verify.py) | Independent mesh verification |
| [tasks.py](tasks.py) | Canonical tasks and reference generators |
| [gate_verify.py](gate_verify.py) | End-to-end verification gate |
| [verify_tier1_parity.py](verify_tier1_parity.py) | Selected parity checks against Blender |
| [stress_matrix_100.py](stress_matrix_100.py) | Broad stress-test matrix |
| [stress_matrix_scenes.py](stress_matrix_scenes.py) | Multi-part scene stress tests |
| [eval_baseline.py](eval_baseline.py) | LLM baseline evaluation |
| [eval_ablation.py](eval_ablation.py) | Ablation experiments |
| [eval_matrix.py](eval_matrix.py) | Multi-model evaluation matrix |
| [eval_mcp_ax.py](eval_mcp_ax.py) | MCP workflow evaluation |
| [autoresearch_runner.py](autoresearch_runner.py) | Autoresearch runner |
| [build_launch_assets.py](build_launch_assets.py) | Launch asset generation |

Historical `colab_autoresearch*.py` scripts target earlier intermediate revisions. Do not reapply embedded patches without checking the target commit.

## 6. Run core checks

Run from the repository root:

```bash
cargo build --release
python3 bench/gate_verify.py
python3 bench/verify.py --help
python3 bench/verify_tier1_parity.py --help
```

Read each script's `--help` output before running it. Full runs may be time-consuming and may require Blender or reference assets.

## 7. Metrics and interpretation

Depending on the script, the suite can measure:

- **Watertightness** and **non-manifold edges**.
- **Chamfer distance** between sampled surfaces.
- **Hausdorff percentile** distances.
- **Generalized Winding Number / IoU** for volume overlap.
- **Slicing checks** across multiple layers.
- **Import parity** with tools such as Blender.

Interpretation requirements:

1. Units, scale, orientation, origin, and sampling strategy must match.
2. Distance metrics depend on point density and reference quality.
3. A watertight mesh is not necessarily dimensionally accurate, strong, or manufacturable.
4. Mesh checks do not replace physical testing, structural analysis, thermal analysis, or process qualification.

## 8. LLM evaluations and API credentials

Some `eval_*` scripts compare model-assisted code-generation workflows and may call external services using `OPENROUTER_API_KEY`.

- Store credentials in a protected environment or CI secret.
- Never put keys in command history, notebooks, output files, or commits.
- Live evaluations may incur provider charges.
- Review prompts and logs for sensitive content.
- Report LLM quality separately from deterministic geometry verification.

## 9. Reproducible reporting

Record the commit SHA, branch, Rust/Python/dependency versions, operating system, hardware, full command, inputs, reference hashes, raw outputs, exit code, and elapsed time.

Archived raw results are kept in `results/`; related narrative reports are indexed in [docs/](../docs/README.md).

## 10. CI strategy

Start with a fast, deterministic, offline subset. Move heavyweight dependencies and live LLM evaluations into separate optional jobs.

Suggested jobs:

- **Build:** compile Forma.
- **Fast verification:** short offline geometry checks.
- **Regression:** canonical tasks and reference comparisons.
- **Extended:** stress tests, Blender checks, and LLM matrices, run manually or on a schedule.

## 11. Related resources

- [Extended benchmark report](../docs/EXTENDED_BENCHMARK_REPORT.md)
- [Verification report](../docs/VERIFICATION_REPORT.md)
- [Research and RAG](../research/README.md)
- [Documentation index](../docs/README.md)
- [Contribution guide](../CONTRIBUTING.md)

## Images and diagrams

<p align="center"><img src="../Images/GitHub-Assets/MES-Section-Header.svg" width="100%" alt="MES section header"></p>

**Forma-generated geometry examples for test development and visual inspection**

![Electronic enclosure preview](../Images/Examples/enclosure/enclosure.png)

![Mounting plate preview](../Images/Examples/mounting-plate/mounting-plate.png)

These are illustrative previews, not substitutes for raw test outputs, reference meshes, or quantitative reports.

## Prepared and maintained by

**Memar Electronic Sanat (MES)**  
*Your partner on the path to designing and building reliable circuits.*

- GitHub: [MEMAR-ELECTRONIC-SANAT](https://github.com/MEMAR-ELECTRONIC-SANAT)
- Telegram: [@Memar_Electronic](https://t.me/Memar_Electronic)
- Instagram: [Memar.Electronic](https://www.instagram.com/Memar.Electronic)
- Email: [Memari.h@gmail.com](mailto:Memari.h@gmail.com)

<p align="center"><img src="../Images/GitHub-Assets/MES_Animated_Logo_640x480.svg" width="150" alt="MES Animated Logo"></p>
