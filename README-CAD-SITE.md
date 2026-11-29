# Drawing to CAD site source notes

This client-facing site is a customized Astro static build based on the MIT-licensed [ScrewFast](https://github.com/mearashadowfax/ScrewFast) architecture. The original `LICENSE` remains in the repository. `site-src/` holds the customized bilingual pages and local converter UI; `site-public/` holds original LPB-01 drawing, CAD renders, videos, and downloads. The unmodified template `src/` is retained as a reference and excluded from this build through `srcDir`.

Use Node 24, run `npm ci`, then `npm run dev` for the local frontend or `npm run build` for static `dist/`. The Python/CadQuery processor is a **separate local project**, not included in this GitHub repository or its static deployment. The converter UI calls it only on localhost. It accepts explicitly dimensioned one-page vector PDF/DXF for candidate CAD processing; pasted screenshots are previewed and checked but do not create STEP. The inquiry form opens a prefilled email draft; clients attach drawings in their own email app.

See the [Chinese user guide](docs/USER_GUIDE_ZH.md), [English user guide](docs/USER_GUIDE_EN.md), [local development and verification](docs/LOCAL_DEVELOPMENT.md), and [interactive repair page proposal](docs/INTERACTIVE_REPAIR_PLAN.md). No real payment or public conversion service is enabled.
