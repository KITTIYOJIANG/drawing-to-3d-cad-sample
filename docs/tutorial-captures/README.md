# Local converter tutorial captures

The Chinese and English tutorial videos use browser screenshots taken from the
actual local `/convert/` and `/en/convert/` flows on 2026-11-30. The input is
[`arc-slot-through.pdf`](../samples/arc-slot-through.pdf), a clearly dimensioned
original regression drawing. The capture passes label review, explicit user
confirmation, background modeling, STEP validation, preview, and download.

The email addresses shown in the captures use the reserved `example.test`
domain. Checkout and free-use counts are local mocks. The captions summarize
observed user actions; they are not a continuous screen recording. The video
does not claim that ambiguous images or incomplete drawings can be converted
into accurate CAD without engineering review.

Regenerate the 20-second MP4s and posters with:

```powershell
python scripts/build_tutorial_videos.py
```

Pillow and FFmpeg are required. The generated files are
`site-public/assets/tutorial-{zh,en}.mp4` and
`site-public/assets/tutorial-poster-{zh,en}.jpg`.
