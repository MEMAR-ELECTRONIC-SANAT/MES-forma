<!-- MES visual identity -->
<p align="center">
  <img src="https://raw.githubusercontent.com/MEMAR-ELECTRONIC-SANAT/Altium-Library/main/Images/GitHub-Assets/MES-Divider.svg" alt="MES Divider" width="100%" />
</p>

<div dir="rtl" align="right">

# MES-forma
### موتور سبک و مستقل مدل‌سازی سه‌بعدی برای عامل‌های هوش مصنوعی

**معمار الکترونیک صنعت | MEMAR ELECTRONIC SANAT (MES)**  
همراه شما در مسیر طراحی و ساخت مدارهای مطمئن

[مخزن MES-forma](https://github.com/MEMAR-ELECTRONIC-SANAT/MES-forma) · [پروژه اصلی Forma](https://github.com/wrong-nebula/forma) · [مستندات پروژه](https://github.com/wrong-nebula/forma/tree/main/docs)

</div>

<p align="center">
  <img src="assets/readme_hero.png" alt="Forma — موتور مدل‌سازی سه‌بعدی مبتنی بر Rust برای AI Agents" width="100%" />
</p>

<div dir="rtl" align="right">

## معرفی پروژه

**Forma** یک موتور مدل‌سازی هندسی سه‌بعدی است که با زبان برنامه‌نویسی **Rust** توسعه داده شده و برای استفاده در ابزارهای هوش مصنوعی، Agentها و گردش‌کارهای خودکار طراحی شده است.

این پروژه قابلیت‌هایی مانند ساخت و ویرایش مش‌های سه‌بعدی (3D Mesh)، انجام عملیات هندسی و Boolean، بررسی توپولوژی و یکپارچگی مش، تولید تصاویر پیش‌نمایش و خروجی گرفتن در قالب‌های متداول سه‌بعدی و CAD را در قالب یک ابزار سبک و قابل اجرا بدون رابط گرافیکی دسکتاپ ارائه می‌کند.

یکی از اهداف اصلی Forma کاهش وابستگی گردش‌کارهای خودکار به اجرای Blender در حالت Headless و اسکریپت‌نویسی شکننده با `bpy` است. در عوض، مدل با زبان توصیفی و زنجیره‌ای **Forma-Pipe** تعریف می‌شود و موتور، عملیات هندسی را اجرا می‌کند.

> این مخزن نسخه Fork شده پروژه اصلی است. حفظ نام، مجوز و انتساب پدیدآورنده اصلی بخشی از این انتشار است؛ هرگونه توسعه یا تغییر اختصاصی MES باید به‌صورت روشن از کد و قابلیت‌های بالادستی تفکیک و مستند شود.

## قابلیت‌ها

- **زبان توصیفی Forma-Pipe:** تعریف مدل با زنجیره‌ای از عملیات مانند `box | bevel | shell | cut` و انتخاب‌گرهای معنایی برای لبه‌ها و سطوح، بدون اتکا به شماره‌گذاری شکننده رأس‌ها.
- **هسته هندسی مبتنی بر Rust:** ساخت و پردازش مش‌های چندوجهی با دقت محاسباتی بالا و پشتیبانی از عملیات Boolean و کنترل شرایط Manifold.
- **ابزارهای مدل‌سازی:** ساخت Primitiveها، برش و اتصال هندسی، Bevel، Shell، Subdivision، Loft، Sweep، Thread و الگوهای تکرار خطی و شعاعی.
- **تحلیل هندسی و کنترل کیفیت:** بررسی فاصله قطعات، مقاطع دوبعدی، ویژگی‌های هندسی، ضخامت دیواره و تشخیص برخی ایرادهای ساختاری مدل.
- **رندر بدون GPU:** تولید تصویر پیش‌نمایش از نماهای مختلف و ترسیم نقشه فنی برداری SVG بدون نیاز به کارت گرافیک.
- **ورودی و خروجی متنوع:** پشتیبانی از قالب‌هایی مانند GLB، GLTF، OBJ، STL، 3MF، STEP، SVG و PNG؛ پشتیبانی از فایل BLEND از طریق پل اختیاری Blender.
- **رابط‌های مناسب اتوماسیون:** ارائه ابزار خط فرمان (CLI)، بسته WebAssembly، کتابخانه JavaScript/TypeScript و سرور MCP.
- **قابل استفاده در محیط‌های محدود:** نسخه WASM و فایل‌های اجرایی Native برای استفاده در مرورگر، Edge، سرور، محیط‌های ابری و محیط‌های بدون دسترسی شبکه.

## معماری و اجزای اصلی

| جزء | کاربرد |
|---|---|
| Forma Core | هسته محاسبات هندسی و پردازش مش |
| Forma-Pipe | زبان توصیفی برای تعریف مدل و زنجیره عملیات |
| CLI | اجرای فرمان‌ها، ساخت مدل، بررسی و خروجی گرفتن |
| WebAssembly (WASM) | اجرای موتور در محیط‌های سازگار با WASM |
| forma-3d | بسته npm برای استفاده در JavaScript و TypeScript |
| forma-mcp | فراهم‌کردن ابزارهای مدل‌سازی برای کلاینت‌های MCP |
| forma-server | سرور HTTP اختیاری برای اجرای پردازش‌ها به‌صورت سرویس |

## کاربردهای پیشنهادی

- تولید خودکار قطعات مکانیکی و محفظه‌های الکترونیکی
- طراحی اولیه قطعات و متعلقات پروژه‌های سخت‌افزاری
- ساخت مدل‌های سه‌بعدی برای نمونه‌سازی و چاپ سه‌بعدی
- تولید فایل‌های قابل استفاده در نرم‌افزارهای CAD و ابزارهای نمایش سه‌بعدی
- اتصال عامل‌های هوش مصنوعی به گردش‌کارهای مدل‌سازی و پردازش هندسی
- تولید پیش‌نمایش و نقشه‌های فنی برای مستندسازی پروژه‌ها

**توجه:** Forma یک موتور هندسی و ابزار تولید مدل است؛ جایگزین کامل یک محیط CAD پارامتریک یا نرم‌افزار جامع طراحی مکانیکی محسوب نمی‌شود. همچنین خروجی STEP این پروژه بر اساس توضیحات بالادستی از سطوح صفحه‌ای چندوجهی ساخته می‌شود و نباید آن را معادل مدل STEP دارای سطوح تحلیلی و NURBS در نظر گرفت.

## شروع سریع

### روش اول: استفاده از نسخه npm و WebAssembly

برای اجرای سریع بدون ساخت نسخه Native، به Node.js و npm نیاز دارید:

```bash
npx -y forma-3d eval --strict --out part.glb --render part.png --draw part.svg <<'EOF'
part = box(40, 25, 4)
  | cut(cyl(5, 8))
EOF
```

این نمونه یک قطعه مکعب‌مستطیلی ایجاد می‌کند، یک سوراخ استوانه‌ای در آن می‌سازد و خروجی‌های GLB، PNG و SVG تولید می‌کند. واحد پیش‌فرض موتور متر است؛ برای طراحی مکانیکی می‌توانید واحد را صریحاً روی میلی‌متر تنظیم کنید.

### روش دوم: ساخت نسخه Native از سورس

پیش‌نیازها:
- Git
- Rust و Cargo
- ابزارهای ساخت متناسب با سیستم‌عامل

```bash
git clone https://github.com/MEMAR-ELECTRONIC-SANAT/MES-forma.git
cd MES-forma
cargo build --release
```

پس از ساخت، فایل اجرایی در مسیر `target/release/` قرار می‌گیرد. برای دریافت آخرین تغییرات پروژه اصلی، تاریخچه و شاخه‌های مخزن بالادستی را نیز بررسی کنید.

### نمونه اجرای CLI

```bash
forma spec
forma eval --strict --out part.glb script.forma
forma render --out preview.png script.forma
forma draw --out blueprint.svg script.forma
forma inspect part.stl
forma lint --json script.forma
```

## اتصال به ابزارهای هوش مصنوعی از طریق MCP

Forma می‌تواند به‌عنوان یک MCP Server در کلاینت‌های سازگار استفاده شود. نمونه پیکربندی:

```json
{
  "mcpServers": {
    "forma": {
      "command": "npx",
      "args": ["-y", "-p", "forma-3d", "forma-3d-mcp"]
    }
  }
}
```

پس از نصب و پیکربندی، ابزارهای Forma می‌توانند برای ارزیابی اسکریپت مدل‌سازی، بررسی هندسه، مدیریت تراکنش‌ها و دریافت خروجی در اختیار Agent قرار بگیرند. جزئیات گزینه‌ها و تنظیمات هر کلاینت در راهنمای رسمی پروژه آمده است.

## مستندات و منابع

| موضوع | پیوند |
|---|---|
| مرکز مستندات | [docs/README.md](https://github.com/wrong-nebula/forma/blob/main/docs/README.md) |
| راهنمای شروع و نصب برای Agentها | [agent-setup.md](https://github.com/wrong-nebula/forma/blob/main/docs/agent-setup.md) |
| راهنمای اتصال AI Agentها | [connect-ai-agents.md](https://github.com/wrong-nebula/forma/blob/main/docs/how-to/connect-ai-agents.md) |
| آموزش ساخت نخستین قطعه | [first-part.md](https://github.com/wrong-nebula/forma/blob/main/docs/tutorials/first-part.md) |
| مرجع زبان و قالب‌ها | [language-and-formats.md](https://github.com/wrong-nebula/forma/blob/main/docs/reference/language-and-formats.md) |
| مرجع CLI | [cli.md](https://github.com/wrong-nebula/forma/blob/main/docs/reference/cli.md) |
| راهنمای مشارکت | [CONTRIBUTING.md](https://github.com/wrong-nebula/forma/blob/main/CONTRIBUTING.md) |
| نقشه راه | [ROADMAP.md](https://github.com/wrong-nebula/forma/blob/main/ROADMAP.md) |

## تصاویر و دیاگرام‌های راهنما

<p align="center">
  <img src="assets/readme_quad_views.png" alt="نمای چهارگانه مدل سه‌بعدی تولیدشده با Forma" width="100%" />
</p>

<p align="center">
  <img src="assets/readme_benchmarks.png" alt="نمودارهای مقایسه عملکرد Forma و Blender" width="100%" />
</p>

## پروژه اصلی (Original Project)

این مخزن از پروژه متن‌باز **Forma** منشعب شده است. توسعه و نگهداری نسخه اصلی بر عهده صاحب مخزن بالادستی و مشارکت‌کنندگان آن است.

- **نام پروژه اصلی:** Forma
- **مخزن اصلی:** [https://github.com/wrong-nebula/forma](https://github.com/wrong-nebula/forma)
- **توسعه‌دهنده / صاحب مخزن اصلی:** [Nebula (@wrong-nebula)](https://github.com/wrong-nebula)
- **زبان اصلی توسعه:** Rust
- **مجوز پروژه:** GNU General Public License v3.0 or later
- **مخزن Fork شده MES:** [MEMAR-ELECTRONIC-SANAT/MES-forma](https://github.com/MEMAR-ELECTRONIC-SANAT/MES-forma)

از توسعه‌دهنده اصلی، **Nebula**، و تمام مشارکت‌کنندگان پروژه Forma برای ایجاد و انتشار این نرم‌افزار قدردانی می‌شود. نام و پیوندهای پروژه اصلی برای حفظ انتساب و امکان پیگیری تغییرات بالادستی درج شده‌اند.

## وضعیت نسخه MES

این مخزن، نسخه Fork شده پروژه اصلی است. تا زمانی که تغییرات اختصاصی در کد اعمال و مستند نشده‌اند، قابلیت‌های فنی معرفی‌شده در این README به پروژه بالادستی نسبت داده می‌شوند. تغییرات آینده MES باید همراه با شرح تغییر، تاریخ و نسخه مربوطه ثبت شوند.

## مجوز استفاده

پروژه اصلی تحت مجوز **GNU GPL v3.0 or later (GPL-3.0-or-later)** منتشر شده است. فایل [LICENSE](LICENSE) در این مخزن مرجع شرایط حقوقی استفاده، بازتوزیع و انتشار نسخه‌های تغییر‌یافته است.

در صورت انتشار نسخه تغییر‌یافته یا توزیع باینری، الزامات GPL از جمله حفظ اعلان‌های حقوقی، اعلام تغییرات و فراهم‌کردن کد منبع متناظر باید رعایت شوند. مجوز و اعلان‌های مربوط به اجزای ثالث نیز باید مطابق شرایط خودشان حفظ شوند.

## تهیه و تدوین

**معمار الکترونیک صنعت | MEMAR ELECTRONIC SANAT (MES)**

همراه شما در مسیر طراحی و ساخت مدارهای مطمئن

- GitHub: [MEMAR-ELECTRONIC-SANAT](https://github.com/MEMAR-ELECTRONIC-SANAT)
- Telegram: [@Memar_Electronic](https://t.me/Memar_Electronic)
- Instagram: [Memar.Electronic](https://www.instagram.com/Memar.Electronic)
- Email: [Memari.h@gmail.com](mailto:Memari.h@gmail.com)

</div>

---

<div dir="ltr" align="left">

# MES-forma
### A Lightweight, Standalone 3D Modeling Engine for AI Agents

**MEMAR ELECTRONIC SANAT (MES)**  
*Your partner on the path to designing and building reliable circuits.*

[ MES-forma Repository](https://github.com/MEMAR-ELECTRONIC-SANAT/MES-forma) · [Original Forma Project](https://github.com/wrong-nebula/forma) · [Project Documentation](https://github.com/wrong-nebula/forma/tree/main/docs)

</div>

<p align="center">
  <img src="assets/readme_hero.png" alt="Forma — Pure-Rust 3D modeling engine for AI agents" width="100%" />
</p>

<div dir="ltr" align="left">

## Project Overview

**Forma** is a three-dimensional geometric modeling engine written in **Rust** and designed for AI agents, automated workflows, and programmatic 3D content generation.

It provides tools for creating and editing 3D meshes, performing geometric and Boolean operations, validating mesh topology, generating previews, and exporting models to common 3D and CAD-related formats—all without requiring a full desktop graphics application.

Forma aims to replace parts of the headless Blender workflow used by automated agents. Instead of relying on brittle `bpy` scripts, models can be described through **Forma-Pipe**, a compact declarative language that chains modeling operations.

> This repository is a fork of the upstream Forma project. Original project attribution, license notices, and upstream references are retained. MES-specific changes will be identified and documented separately when introduced.

## Key Features

- **Declarative Forma-Pipe language:** Build models through operation chains such as `box | bevel | shell | cut`, using semantic edge and face selectors rather than fragile vertex indices.
- **Pure-Rust geometry kernel:** Create and process polygonal meshes with Boolean operations and manifold validation.
- **Modeling operations:** Primitives, cuts, bevels, shells, subdivision, lofts, sweeps, threads, and linear or radial patterns.
- **Geometry inspection and validation:** Query clearances, cross-sections, geometric features, wall thickness, and potential modeling issues.
- **Zero-GPU rendering:** Generate multi-view previews and vector SVG technical drawings without requiring a graphics card.
- **Multiple import and export formats:** GLB, GLTF, OBJ, STL, 3MF, STEP, SVG, and PNG; BLEND export through an optional Blender bridge.
- **Automation interfaces:** Command-line interface (CLI), WebAssembly, JavaScript/TypeScript package, and MCP server.
- **Flexible deployment:** Run in browsers, edge environments, servers, cloud platforms, agent VMs, and selected offline environments.

## Architecture

| Component | Purpose |
|---|---|
| Forma Core | Geometric computation and mesh processing |
| Forma-Pipe | Declarative modeling language |
| CLI | Model evaluation, inspection, and export |
| WebAssembly (WASM) | Execution in compatible WASM runtimes |
| forma-3d | npm package for JavaScript and TypeScript |
| forma-mcp | MCP server for AI clients |
| forma-server | Optional HTTP worker service |

## Potential Applications

- Automated mechanical parts and electronic enclosures
- Early-stage mechanical design for hardware projects
- 3D-printable models and rapid prototyping
- CAD and 3D visualization asset generation
- AI-assisted modeling and geometry-processing pipelines
- Technical previews and engineering documentation

**Scope note:** Forma is a geometry engine and model-generation tool, not a complete parametric CAD workstation. According to the upstream documentation, its STEP output represents faceted planar geometry and should not be assumed to provide analytic cylinders or NURBS surfaces.

## Quick Start

### Option 1: Run through npm and WebAssembly

Node.js and npm are required:

```bash
npx -y forma-3d eval --strict --out part.glb --render part.png --draw part.svg <<'EOF'
part = box(40, 25, 4)
  | cut(cyl(5, 8))
EOF
```

This example creates a rectangular solid, cuts a cylindrical hole, and generates GLB, PNG, and SVG outputs. The default unit is meters; explicitly set millimeters for mechanical designs when appropriate.

### Option 2: Build the Native Rust Version

Requirements:
- Git
- Rust and Cargo
- Platform-specific build tools

```bash
git clone https://github.com/MEMAR-ELECTRONIC-SANAT/MES-forma.git
cd MES-forma
cargo build --release
```

The executable is generated under `target/release/`. Check the upstream repository for the latest source changes and branch updates.

### CLI Examples

```bash
forma spec
forma eval --strict --out part.glb script.forma
forma render --out preview.png script.forma
forma draw --out blueprint.svg script.forma
forma inspect part.stl
forma lint --json script.forma
```

## Connect AI Tools through MCP

Forma can be configured as an MCP server in compatible clients. Example configuration:

```json
{
  "mcpServers": {
    "forma": {
      "command": "npx",
      "args": ["-y", "-p", "forma-3d", "forma-3d-mcp"]
    }
  }
}
```

Once configured, MCP clients can use Forma tools to evaluate modeling scripts, inspect geometry, manage transactions, and export model data. Refer to the upstream documentation for client-specific setup instructions.

## Documentation and Resources

| Topic | Resource |
|---|---|
| Documentation hub | [docs/README.md](https://github.com/wrong-nebula/forma/blob/main/docs/README.md) |
| Agent setup | [agent-setup.md](https://github.com/wrong-nebula/forma/blob/main/docs/agent-setup.md) |
| AI agent integration | [connect-ai-agents.md](https://github.com/wrong-nebula/forma/blob/main/docs/how-to/connect-ai-agents.md) |
| First modeling tutorial | [first-part.md](https://github.com/wrong-nebula/forma/blob/main/docs/tutorials/first-part.md) |
| Language and formats | [language-and-formats.md](https://github.com/wrong-nebula/forma/blob/main/docs/reference/language-and-formats.md) |
| CLI reference | [cli.md](https://github.com/wrong-nebula/forma/blob/main/docs/reference/cli.md) |
| Contribution guide | [CONTRIBUTING.md](https://github.com/wrong-nebula/forma/blob/main/CONTRIBUTING.md) |
| Roadmap | [ROADMAP.md](https://github.com/wrong-nebula/forma/blob/main/ROADMAP.md) |

## Reference Images and Diagrams

<p align="center">
  <img src="assets/readme_quad_views.png" alt="Four-view 3D model preview generated by Forma" width="100%" />
</p>

<p align="center">
  <img src="assets/readme_benchmarks.png" alt="Forma and Blender benchmark comparison charts" width="100%" />
</p>

## Original Project

This repository is forked from the original open-source **Forma** project. Development and maintenance of the upstream codebase remain attributed to its original owner and contributors.

- **Original project:** Forma
- **Original repository:** [https://github.com/wrong-nebula/forma](https://github.com/wrong-nebula/forma)
- **Original developer / repository owner:** [Nebula (@wrong-nebula)](https://github.com/wrong-nebula)
- **Primary language:** Rust
- **Project license:** GNU General Public License v3.0 or later
- **MES fork:** [MEMAR-ELECTRONIC-SANAT/MES-forma](https://github.com/MEMAR-ELECTRONIC-SANAT/MES-forma)

We acknowledge and appreciate **Nebula** and all Forma contributors for creating and publishing the original project. These references are provided to preserve attribution and make upstream development traceable.

## MES Fork Status

This repository is a fork of the upstream project. Unless a change is explicitly implemented and documented in this fork, the technical capabilities described above should be attributed to the upstream Forma project. Future MES-specific modifications should include a description, date, and relevant version.

## License

The upstream project is distributed under the **GNU General Public License v3.0 or later (GPL-3.0-or-later)**. The [LICENSE](LICENSE) file in this repository is the authoritative reference for the terms governing use, redistribution, and modified versions.

When redistributing modified source or binaries, comply with the GPL requirements, including preserving legal notices, identifying modifications, and providing the corresponding source code. Third-party components may be subject to their own license terms.

## Created and Maintained by

**MEMAR ELECTRONIC SANAT (MES)**

*Your partner on the path to designing and building reliable circuits.*

- GitHub: [MEMAR-ELECTRONIC-SANAT](https://github.com/MEMAR-ELECTRONIC-SANAT)
- Telegram: [@Memar_Electronic](https://t.me/Memar_Electronic)
- Instagram: [Memar.Electronic](https://www.instagram.com/Memar.Electronic)
- Email: [Memari.h@gmail.com](mailto:Memari.h@gmail.com)

</div>

<p align="center">
  <img src="https://raw.githubusercontent.com/MEMAR-ELECTRONIC-SANAT/Altium-Library/main/Images/GitHub-Assets/MES_Animated_Logo_640x480.svg" alt="MEMAR ELECTRONIC SANAT — MES" width="240" />
</p>
