# Drawing to 3D: local prototype guide

> Version: 2026-11-29. This describes the local prototype. It does not mean that the public website has a deployed CAD processor or live payments.

## What works

The local `/en/convert/` page accepts a one-page vector PDF, a DXF drawing, or a PNG/JPEG/WebP screenshot, up to 2 MB. A clearly dimensioned PDF/DXF with a recognized top-view outline can produce a **candidate** STEP solid, STL mesh, SVG preview, and validation record. A screenshot can be pasted or dropped and previewed, but image OCR, multi-view reconstruction, and dimensional confirmation are not yet reliable. Screenshot inspection returns a review checklist and **does not generate STEP**.

Tested geometry includes rectangular plates, vertex-dimensioned polygonal plates, rectangular blocks, L brackets, and through holes. Rectangular plates also support one straight obround, rectangular, or circular arc slot (through or blind), a rectangular blind pocket, or one straight-edge polygon cut. Interacting features and other geometry still require review.

## Prepare a drawing

- Use selectable text and vector paths in a one-page PDF, or an explicitly millimetre/inch DXF. A scan or photo enters the screenshot review path.
- State the part family, units, envelope dimensions, and thickness/height. Give each hole a diameter and center. Give each slot its type, location, dimensions, orientation, and blind depth where applicable.
- The declared top-view outline and features must agree with the drawing vectors. Dimension lines and front/side-view correspondence are not yet verified by the system.
- Missing or contradictory critical dimensions, tolerances, threads, counterbores, chamfers, fillets, bends, and unclear views require engineering review.

Try the original fixtures: [dimensioned arc slot](samples/arc-slot-through.pdf) should pass; [conflicting arc radius](samples/arc-slot-conflict.pdf) should stop for review.

## Convert a PDF/DXF locally

1. With the local frontend and backend running on the **same computer**, open `http://127.0.0.1:4321/en/convert/`.
2. Select a PDF/DXF, enter a contact email, and choose **Check drawing labels**. The email is an unverified mock trial identifier.
3. Compare every listed feature with the source. Correct or review any missing, conflicting, or unsupported item before proceeding.
4. Confirm the interpretation and choose **Generate 3D model**. The page shows task stages, progress, and an estimated remaining time.
5. Rotate the STL preview and download the ZIP containing `model.step`, `model.stl`, `preview.svg`, and `validation.json`. STEP is a CAD solid, not a native SolidWorks feature tree. The download link expires after 24 hours.

Solid validity, envelope, volume, hole, depth, and recognized top-view checks compare the output with **interpreted labels**. They do not approve the entire drawing or manufacturing tolerances.

## Paste a screenshot

Click the paste area and press **Ctrl+V**, or drop a PNG/JPEG/WebP image. Inspect screenshot shows the original image and a list of information requiring confirmation. It does not use a free attempt, charge, or create STEP. Supply the source PDF/DXF and resolve critical dimensions to request accurate reconstruction.

## Trial, privacy, and availability

The local prototype simulates two free successful conversions per unverified email, followed by a **mock ¥49 checkout**. No real payment is taken. The public static site has no deployed CadQuery backend and cannot process uploads. Local PDF/DXF jobs store source, output, and task records; download access expires after 24 hours, but this prototype does **not** promise automatic disk deletion. Screenshot inspection validates the request without creating a CAD job.

For a project inquiry, email `zexuanzjb@gmail.com` with the part count, use, required STEP/STL outputs, unresolved dimensions, and deadline.
