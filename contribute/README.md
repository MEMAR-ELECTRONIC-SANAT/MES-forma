<p align="center"><img src="../Images/GitHub-Assets/MES-Divider.svg" width="100%" alt="MES Divider"></p>

# Forma Development Blueprints & Design Notes
<p align="center"><img src="../Images/GitHub-Assets/MES-Hero-Banner.svg" width="100%" alt="MES development blueprints"></p>

Design proposals and feasibility notes for optional Forma capabilities. These documents describe directions and contracts; they do not imply that every proposal is implemented or released.

[Repository](../) · [Contributing guide](../CONTRIBUTING.md) · [Roadmap](../ROADMAP.md) · [Documentation](../docs/README.md)

<div dir="rtl" align="right">

# طرح‌های توسعه و یادداشت‌های طراحی Forma

پوشه `contribute/` محل نگهداری طرح‌های فنی، پیشنهادهای توسعه و بررسی امکان‌سنجی قابلیت‌های آینده Forma است. محتوای این بخش باید به‌عنوان **طرح و سند طراحی** خوانده شود، نه فهرست قابلیت‌های قطعی و منتشرشده.

پیش از شروع یک تغییر بزرگ، ابتدا [راهنمای مشارکت](../CONTRIBUTING.md) و [نقشه راه](../ROADMAP.md) را بررسی کنید و برای هماهنگی دامنه کار، یک Issue ثبت کنید.

## ۱. هدف این پوشه

- ثبت مسئله و نیاز مهندسی پیش از پیاده‌سازی.
- تعریف مرز مسئولیت افزونه‌های اختیاری و هسته اصلی.
- مشخص کردن قراردادهای ورودی/خروجی و معیارهای پذیرش.
- بررسی هزینه نگهداری، اندازه باینری، وابستگی‌ها و سازگاری با WASM/MCP.
- جلوگیری از پیاده‌سازی موازی یا تغییرات ناسازگار با معماری موجود.

## ۲. نقشه طرح‌های موجود

| سند | حوزه | وضعیت/دامنه |
|---|---|---|
| [forma-print.md](forma-print.md) | افزونه چاپ سه‌بعدی | DFM، پروفایل چاپگر، جهت‌دهی قطعه و Multi-color 3MF |
| [forma-ue.md](forma-ue.md) | افزونه Unreal Engine | Collision، UV2، LOD و خروجی‌های مرتبط |
| [craftsmanship.md](craftsmanship.md) | کیفیت و تجربه زبان | نقد هندسه، قراردادهای Assert، Macro و حالت‌های Preview |
| [retopo.md](retopo.md) | Retopology | یادداشت امکان‌سنجی Quad Retopology |

## ۳. ارتباط میان طرح‌ها و هسته

```mermaid
flowchart TD
  A[Forma Core] --> B[Geometry / Mesh APIs]
  B --> C[Optional forma-print]
  B --> D[Optional forma-ue]
  A --> E[Core craftsmanship proposals]
  F[Retopology feasibility] -. evaluation .-> B
  C --> G[DFM / Printer workflows]
  D --> H[Game engine asset pipeline]
```

افزونه‌ها باید تا حد امکان از APIهای پایدار هسته استفاده کنند و وابستگی‌های سنگین یا تخصصی را به‌صورت Opt-in نگه دارند. هر تغییری که اندازه باینری، تعداد توکن‌های MCP، زمان اجرا یا قابلیت حمل WASM را تحت تأثیر قرار می‌دهد باید با عدد و روش قابل تکرار ارزیابی شود.

## ۴. چرخه پیشنهادی توسعه

1. **تعریف مسئله:** کاربر هدف، سناریو، محدودیت‌ها و موارد خارج از دامنه را مشخص کنید.
2. **بررسی معماری:** APIهای موجود، قابلیت‌های مشابه و محدودیت‌های هسته را بررسی کنید.
3. **طرح فنی:** ساختار داده، رابط عمومی، خطاها، وابستگی‌ها و رفتارهای سازگار را مستند کنید.
4. **نمونه اولیه:** کوچک‌ترین نمونه قابل اجرا را بسازید؛ پیش از تثبیت API از توسعه گسترده خودداری کنید.
5. **آزمون:** آزمون واحد، آزمون یکپارچه، آزمون هندسه و در صورت لزوم آزمون WASM/MCP اضافه کنید.
6. **سنجش:** زمان، حافظه، حجم باینری و اثر بر بسته انتشار را ثبت کنید.
7. **مستندسازی و بازبینی:** راهنمای کاربر، محدودیت‌ها، مثال‌ها و تغییرات ناسازگار را درج کنید.

## ۵. چک‌لیست پیش از Pull Request

- [ ] مسئله و معیار پذیرش در Issue روشن است.
- [ ] سند طراحی با رفتار واقعی کد هم‌خوانی دارد.
- [ ] API عمومی و وابستگی‌های جدید توجیه شده‌اند.
- [ ] مسیرهای Native و WASM، در صورت پشتیبانی، بررسی شده‌اند.
- [ ] آزمون‌های مرتبط و آزمون‌های Regression اجرا شده‌اند.
- [ ] هزینه باینری، حافظه و زمان اجرا اندازه‌گیری شده است.
- [ ] مستندات فارسی/انگلیسی و مثال‌ها به‌روز هستند.
- [ ] مجوزها، انتساب منابع و اطلاعات محرمانه بررسی شده‌اند.

## ۶. ثبت پیشنهاد جدید

برای پیشنهاد جدید، یک فایل Markdown با نام روشن اضافه کنید. پیشنهاد باید شامل مسئله، انگیزه، دامنه، طراحی پیشنهادی، گزینه‌های جایگزین، ریسک‌ها، وابستگی‌ها، معیارهای پذیرش و وضعیت پیاده‌سازی باشد.

قابلیت‌های تأییدنشده را با عباراتی مانند «پیشنهادی»، «در حال بررسی» یا «پیاده‌سازی‌نشده» مشخص کنید. از نشان دادن آن‌ها به‌عنوان ویژگی موجود در README اصلی خودداری کنید.

## ۷. پیوندهای مفید

- [CONTRIBUTING.md](../CONTRIBUTING.md) — استاندارد مشارکت و توسعه.
- [ROADMAP.md](../ROADMAP.md) — وضعیت و اولویت‌های پروژه.
- [docs/README.md](../docs/README.md) — فهرست مستندات فنی.
- [research/README.md](../research/README.md) — شواهد پژوهشی و پایگاه دانش.
- [bench/README.md](../bench/README.md) — آزمون‌ها و سنجش‌های مستقل.

## تصاویر و دیاگرام‌های راهنما

<p align="center"><img src="../Images/GitHub-Assets/MES-Section-Header.svg" width="100%" alt="MES section header"></p>

دیاگرام معماری بالا رابطه میان هسته و افزونه‌های پیشنهادی را نشان می‌دهد. این تصویر یک نقشه مفهومی است و به‌تنهایی به معنی وجود یا انتشار افزونه‌ها نیست.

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

The `contribute/` directory contains design proposals, development blueprints, and feasibility notes for possible Forma capabilities. These documents describe intended directions and design contracts. They must not be interpreted as proof that a feature is implemented, enabled, or released.

Before starting a substantial change, read the [contribution guide](../CONTRIBUTING.md) and [roadmap](../ROADMAP.md), then open an issue to agree on scope.

## 2. Current blueprints

| Document | Area | Scope |
|---|---|---|
| [forma-print.md](forma-print.md) | 3D-printing addon | DFM checks, printer profiles, auto-orientation, multi-color 3MF |
| [forma-ue.md](forma-ue.md) | Unreal Engine addon | Collision meshes, UV2, LODs, and related exports |
| [craftsmanship.md](craftsmanship.md) | Language and core quality | Geometry critique, assertion contracts, macros, preview modes |
| [retopo.md](retopo.md) | Retopology | Quad-retopology feasibility note |

## 3. Relationship to the core

```mermaid
flowchart TD
  A[Forma Core] --> B[Geometry / Mesh APIs]
  B --> C[Optional forma-print]
  B --> D[Optional forma-ue]
  A --> E[Core craftsmanship proposals]
  F[Retopology feasibility] -. evaluation .-> B
  C --> G[DFM / Printer workflows]
  D --> H[Game engine asset pipeline]
```

Addons should consume stable core APIs and keep specialized or heavy dependencies opt-in wherever practical. Any proposal affecting binary size, MCP schema tokens, runtime, or WASM portability should include reproducible measurements.

## 4. Recommended development lifecycle

1. **Problem definition:** document the user, use case, constraints, and non-goals.
2. **Architecture review:** inspect existing APIs, adjacent features, and core limitations.
3. **Technical proposal:** specify data structures, public interfaces, errors, dependencies, and compatibility.
4. **Prototype:** build the smallest working proof before expanding or stabilizing the API.
5. **Testing:** add unit, integration, geometry, and relevant WASM/MCP tests.
6. **Measurement:** record runtime, memory, binary size, and package impact.
7. **Documentation and review:** explain usage, limitations, examples, and breaking changes.

## 5. Pull request checklist

- [ ] The issue and acceptance criteria are clear.
- [ ] The design note matches the implementation.
- [ ] Public API and new dependencies are justified.
- [ ] Native and WASM paths are checked where supported.
- [ ] Relevant tests and regression tests pass.
- [ ] Binary, memory, and runtime costs are measured.
- [ ] Persian/English documentation and examples are updated.
- [ ] Licensing, attribution, and secret handling are reviewed.

## 6. Proposing a new feature

Add a clearly named Markdown proposal covering the problem, motivation, scope, proposed design, alternatives, risks, dependencies, acceptance criteria, and implementation status.

Mark unimplemented work explicitly as **proposed**, **under investigation**, or **not implemented**. Do not describe a proposal as an existing feature in the main project README.

## 7. Related resources

- [Contribution guide](../CONTRIBUTING.md)
- [Project roadmap](../ROADMAP.md)
- [Documentation index](../docs/README.md)
- [Research knowledge base](../research/README.md)
- [Benchmark suite](../bench/README.md)

## Images and diagrams

<p align="center"><img src="../Images/GitHub-Assets/MES-Section-Header.svg" width="100%" alt="MES section header"></p>

The architecture diagram above is a conceptual map of the core and proposed addons. It does not assert that every addon is implemented or released.

## Prepared and maintained by

**Memar Electronic Sanat (MES)**  
*Your partner on the path to designing and building reliable circuits.*

- GitHub: [MEMAR-ELECTRONIC-SANAT](https://github.com/MEMAR-ELECTRONIC-SANAT)
- Telegram: [@Memar_Electronic](https://t.me/Memar_Electronic)
- Instagram: [Memar.Electronic](https://www.instagram.com/Memar.Electronic)
- Email: [Memari.h@gmail.com](mailto:Memari.h@gmail.com)

<p align="center"><img src="../Images/GitHub-Assets/MES_Animated_Logo_640x480.svg" width="150" alt="MES Animated Logo"></p>
