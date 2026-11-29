# Local development and verification

The Astro website and CadQuery processor are currently **separate local Git repositories**. This GitHub repository contains the static website, not the Python processor. Cloning this repository alone builds the pages, but does not enable `/api/validate`, `/api/jobs`, or screenshot inspection. The public deployment remains static; payment is mock-only.

## Requirements and startup

Use Node 24 for Astro, Python 3.12 for the companion `cad_drawing` project, and the dependencies in its `requirements.txt`. Place the two directories next to each other as `cad_site/` and `cad_drawing/`.

```powershell
# Terminal 1, in cad_drawing/
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe self_service\server.py

# Terminal 2, in cad_site/
npm ci
npm run dev -- --host 127.0.0.1 --port 4321
```

Open `/convert/` or `/en/convert/` at `http://127.0.0.1:4321`. The browser calls the Python service only when the hostname is `localhost` or `127.0.0.1`; the service binds to `127.0.0.1:8765` and allows the local Astro origin. The two small PDF fixtures in [`samples/`](samples/) can exercise a passing conversion and a source-vector contradiction.

## Current API boundaries

| Route | Current behavior |
| --- | --- |
| `GET /api/health` | Local service health; reports mock payment. |
| `POST /api/validate` | PDF/DXF parse, normalization, Engineering IR, and recognized top-view cross-check. Returns a candidate spec or a review reason. |
| `POST /api/image/inspect` | Validates PNG/JPEG/WebP size and decoding. Always returns `needs_review`; no OCR dimensions or CAD job. |
| `GET /api/quote?email=...` | Unverified email-based mock free-use count and mock price. |
| `POST /api/jobs` | Revalidates supported PDF/DXF and queues a local CadQuery subprocess. |
| `GET /api/jobs/{id}` | Token-protected task status, stage progress, estimated remaining time, and result metadata. |
| `GET /api/jobs/{id}/download` | Token-protected ZIP; link expires after 24 hours. |

The browser previews STL with Three.js. STEP is generated with CadQuery/Open CASCADE, re-imported, and checked against interpreted dimensions. It is not proof of complete engineering-drawing correctness. Source evidence remains document-level; dimension-line and side/front-view validation are incomplete.

## Checks

In `cad_site/`, run `npm run build`. GitHub Actions currently runs `npm ci` and this build on `main`/`master` pushes and pull requests; it does **not** run the Python suite.

In the companion `cad_drawing/` project, first generate the original 20-case corpus, then run its checks:

```powershell
.venv\Scripts\python.exe quality_suite\run_suite.py
.venv\Scripts\python.exe quality_suite\evaluate_converter.py
.venv\Scripts\python.exe quality_suite\check_upgrade.py
.venv\Scripts\python.exe quality_suite\check_slots.py
.venv\Scripts\python.exe quality_suite\check_arc_slots.py
.venv\Scripts\python.exe quality_suite\check_profiles.py
.venv\Scripts\python.exe quality_suite\check_polygon_cuts.py
.venv\Scripts\python.exe quality_suite\check_image_intake.py
.venv\Scripts\python.exe self_service\check_transaction.py
```

Run the transaction check when no other service occupies port 8765. The original corpus has 20 drawings in PDF and DXF, for 40 attempts. The last recorded regression had 28 verified candidates and 12 review-required results. New feature fixtures use independently constructed reference STEP models and two-way Boolean differences. `production_safe=false` remains the release gate.

## Before a public service

Deploy a separate, isolated Python worker and durable queue; verify identity and quotas; enforce CPU/memory/time limits; scan private uploads; implement deletion after expiry; add structured audit logs and a support/review workflow. Real checkout needs server-side payment verification and refund reconciliation. No public payment or production worker is enabled by this repository.
