"""Build bilingual 20-second tutorials from captured local converter screens.

The source JPEGs are actual browser screenshots from a successful local test
with docs/samples/arc-slot-through.pdf. Text cards explain the user actions;
they do not imply that arbitrary drawings can be converted automatically.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
CAPTURES = ROOT / "docs" / "tutorial-captures"
OUTPUT = ROOT / "site-public" / "assets"
SIZE = (1280, 720)
FPS = 24
FRAMES = 20 * FPS

STEPS = {
    "zh": [
        ("zh-01.jpg", "进入本地转换页", "准备尺寸明确的单页矢量 PDF / DXF"),
        ("zh-02.jpg", "上传图纸并填写邮箱", "这里使用原创测试图纸 arc-slot-through.pdf"),
        ("zh-03.jpg", "检查识别到的尺寸", "逐项比对外形、槽位置与原图标注"),
        ("zh-04.jpg", "核对后勾选确认", "确认候选特征无误，再点击生成模型"),
        ("zh-progress.jpg", "查看建模进度", "百分比显示真实阶段，剩余时间是估算"),
        ("zh-preview.jpg", "查看三维预览", "本例 STEP 已通过实体、尺寸与特征检查"),
        ("zh-08.jpg", "下载结果文件", "获取 STEP、STL 与核对记录；其他视图仍需工程复核"),
    ],
    "en": [
        ("en-01.jpg", "Open the local converter", "Start with a clearly dimensioned one-page vector PDF / DXF"),
        ("en-02.jpg", "Upload and enter an email", "This walkthrough uses the original arc-slot-through.pdf sample"),
        ("en-03.jpg", "Check the recognized dimensions", "Compare the envelope and arc-slot callouts with the source"),
        ("en-04.jpg", "Confirm the candidate features", "Only generate after checking the source drawing"),
        ("en-progress.jpg", "Follow the build progress", "Percent shows actual stages; remaining time is an estimate"),
        ("en-preview.jpg", "Inspect the 3D preview", "This STEP passed solid, envelope, volume and feature checks"),
        ("en-download.jpg", "Download the files", "Get STEP, STL and checks; other views still need review"),
    ],
}


def font(size: int, *, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (
        [Path("C:/Windows/Fonts/msyhbd.ttc"), Path("C:/Windows/Fonts/msyh.ttc")]
        if bold
        else [Path("C:/Windows/Fonts/msyh.ttc")]
    )
    candidates.extend([Path("C:/Windows/Fonts/arial.ttf")])
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), size)
    raise RuntimeError("No suitable font found for the tutorial captions")


def render_slide(locale: str, number: int, source: Path, title: str, detail: str) -> Image.Image:
    screenshot = Image.open(source).convert("RGB").resize(SIZE, Image.Resampling.LANCZOS)
    canvas = screenshot.convert("RGBA")
    overlay = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    draw.rounded_rectangle((1060, 18, 1252, 53), radius=17, fill=(12, 37, 61, 226))
    draw.text((1078, 25), "LOCAL DEMO" if locale == "en" else "本地演示", font=font(18, bold=True), fill="white")
    draw.rectangle((0, 614, 1280, 720), fill=(10, 30, 51, 240))
    draw.rounded_rectangle((28, 635, 84, 691), radius=13, fill=(40, 137, 205, 255))
    draw.text((40, 649), f"{number:02d}", font=font(22, bold=True), fill="white")
    draw.text((105, 626), title, font=font(27, bold=True), fill="white")
    draw.text((107, 671), detail, font=font(17), fill=(203, 222, 238, 255))
    draw.rectangle((0, 714, round(1280 * number / 7), 720), fill=(68, 180, 230, 255))
    return Image.alpha_composite(canvas, overlay).convert("RGB")


def build(locale: str) -> None:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg is required to build tutorial videos")
    with tempfile.TemporaryDirectory(prefix=f"cad-tutorial-{locale}-") as temporary:
        work = Path(temporary)
        slides: list[Path] = []
        for index, (filename, title, detail) in enumerate(STEPS[locale], 1):
            slide = render_slide(locale, index, CAPTURES / filename, title, detail)
            slide_path = work / f"slide-{index:02d}.png"
            slide.save(slide_path, optimize=True)
            slides.append(slide_path)
            if index == 1:
                slide.save(OUTPUT / f"tutorial-poster-{locale}.jpg", quality=90)
        playlist = work / "slides.txt"
        entries = []
        for slide in slides:
            entries.extend([f"file '{slide.as_posix()}'", f"duration {20 / 7:.9f}"])
        entries.append(f"file '{slides[-1].as_posix()}'")
        playlist.write_text("\n".join(entries) + "\n", encoding="utf-8")
        output = OUTPUT / f"tutorial-{locale}.mp4"
        subprocess.run(
            [
                ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                "-i", str(playlist), "-vf", f"fps={FPS},format=yuv420p", "-frames:v", str(FRAMES),
                "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-movflags", "+faststart", str(output),
            ],
            check=True,
        )
        print(output)


if __name__ == "__main__":
    for language in STEPS:
        build(language)
