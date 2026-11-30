# Drawing to 3D CAD | 工程图转三维 CAD

**A dimension-led 2D drawing to 3D CAD service sample.** This project shows how a clearly dimensioned mechanical drawing can be rebuilt as a CAD solid, exported to STEP/STL, and reviewed against recorded dimensions.

**工程图转三维 CAD 服务样品：**展示如何根据尺寸明确的机械图纸重建 CAD 实体、导出 STEP/STL，并用尺寸记录进行复核。

![LPB-01 engineering drawing and CAD views](site-public/assets/technical-showcase.png)

## See the work

- [Open the bilingual service site](https://drawing-to-cad-studio.zexuanzjb.chatgpt.site/) *(currently private preview; access may be limited)*
- [Watch the English 20-second user tutorial](site-public/assets/tutorial-en.mp4)
- [观看中文版 20 秒操作教程](site-public/assets/tutorial-zh.mp4)
- [How the tutorial was captured and regenerated](docs/tutorial-captures/README.md)
- [Read the dimension comparison report](site-public/assets/comparison-report.pdf)
- [Download the complete sample package](site-public/assets/sample-package.zip)
- [View the original structured drawing (PDF)](site-public/assets/source-drawing.pdf)
- [Inspect the STEP assembly](site-public/assets/assembly.step)

## Current prototype documentation

- [中文使用说明](docs/USER_GUIDE_ZH.md) · [English user guide](docs/USER_GUIDE_EN.md)
- [Local setup, API boundaries and verification](docs/LOCAL_DEVELOPMENT.md)
- [Interactive drawing repair page: design and phased plan](docs/INTERACTIVE_REPAIR_PLAN.md) — proposal only; not yet implemented

The repository builds a static website. Its local `/convert/` and `/en/convert/` pages can talk to a **separate, local-only** Python/CadQuery backend when it is running on the same computer. The public static site does not currently process CAD jobs or collect payments. Screenshots can be pasted into the local page for preview and review; screenshot-to-STEP is not implemented.

## Sample scope

The LPB-01 demonstrator is a two-piece locating-pin bracket: one mounting bracket and one pin. Its drawing specifies the overall envelope, plate thicknesses, mounting-hole locations, bore, pin, and pin head. The project includes a CadQuery model, STEP and STL exports, front/side/isometric views, a 20-second video, and a check report.

The sample records nominal geometry checks. It does not claim manufacturing approval: material, finish, fit class, and production tolerances need project-specific engineering confirmation.

## How the service handles a drawing

1. Check that the PDF/DXF is readable and dimensioned well enough for the agreed scope.
2. List missing, conflicting, or uncertain dimensions and ask the client to confirm them before modeling affected features.
3. Build the CAD solids and compare key dimensions and exports with the confirmed drawing.
4. Deliver the agreed STEP/STL files, views, and a concise check record.

Blurry photographs and incomplete drawings are not treated as exact inputs. Human review is required when geometry, dimensions, or tolerances are unclear. Current automated source comparison covers recognized top-view geometry only; dimension-line and other-view verification remain incomplete.

## Run the website locally

```bash
npm install
npm run dev
```

Build the static site with `npm run build`. The bilingual site source is in `site-src/`; original demonstrator assets are in `site-public/assets/`.

## Trial and inquiries

The **local prototype** simulates two free successful PDF/DXF conversions per unverified email, then displays a mock ¥49 checkout. It collects no real payment. These counters are not a public beta entitlement. The local backend stores PDF/DXF task files and results; its 24-hour download expiry is not an automatic deletion guarantee. Screenshot inspection does not create a CAD job.

For an actual service inquiry, email **zexuanzjb@gmail.com** with the drawing format, part count, intended use, required outputs, unresolved dimensions/tolerances, and deadline. The portfolio inquiry button opens a prefilled email draft; the client attaches drawings in their email app.

## Credits and license

The website architecture is adapted from [ScrewFast](https://github.com/mearashadowfax/ScrewFast), distributed under the MIT License; the upstream `LICENSE` is included. LPB-01 sample drawing/model/render assets are original portfolio demonstrator material.
