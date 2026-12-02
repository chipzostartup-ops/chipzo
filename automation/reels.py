#!/usr/bin/env python3
"""Render the Instagram Reel script into a 1080x1920 silent MP4.

Same philosophy as cards.py: no AI, no paid tools, same input gives the same
pixels. The reel script (instagram_reel.txt) already lists timed beats, so the
renderer only has to lay each beat out as a full-screen scene, fade it in, and
show a progress bar so the clip feels like motion rather than a slideshow.

    python automation/reels.py --slug fifo-depth-calculation
    python automation/reels.py --all

Output: content/reels/<slug>/reel.mp4 (small, committed, so the raw GitHub URL
is a public address a scheduler can fetch, exactly like the carousel cards).

Encoding needs ffmpeg. GitHub's ubuntu runners ship with it. Locally it is
found on PATH, or through the optional `imageio-ffmpeg` package, which bundles
a binary. If neither exists the script says so and stops; it never writes a
half-finished file.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))

# Reuse the carousel's fonts, colours and text wrapping so the two formats look
# like one brand. Only the canvas size differs.
import cards  # noqa: E402
from common import OUT, ROOT  # noqa: E402

W, H = 1080, 1920
FPS = 12          # drawn frames per second; ffmpeg upsamples to 30 for players
FADE = 0.35       # seconds for each scene's fade-in
REELS_DIR = ROOT / "content" / "reels"
MIN_SECONDS, MAX_SECONDS = 15, 60


def parse_script(text: str) -> list[dict]:
    """Return scenes: [{start, end, kind, text}] in order."""
    scenes: list[dict] = []
    lines = text.splitlines()
    head = re.compile(r"^\s*(\d+)\s*-\s*(\d+)s\s+(HOOK|BEAT\s*\d*|CTA)\b", re.I)
    for idx, raw in enumerate(lines):
        m = head.match(raw)
        if not m:
            continue
        kind = m.group(3).split()[0].lower()
        body = ""
        for follow in lines[idx + 1 : idx + 4]:
            if head.match(follow) or follow.startswith("==="):
                break
            if kind == "hook":
                q = re.search(r'"(.+)"', follow)
                if q:
                    body = q.group(1)
                    break
            say = re.match(r'^\s*Say:\s*(.+)$', follow)
            if say:
                body = say.group(1).strip().strip('"')
                break
        if body:
            scenes.append({"start": int(m.group(1)), "end": int(m.group(2)), "kind": kind, "text": body})
    return scenes


def find_ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg  # type: ignore

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        raise RuntimeError(
            "ffmpeg not found. Install it (apt install ffmpeg) or run "
            "`py -3 -m pip install imageio-ffmpeg` for a bundled binary."
        )


def scene_image(scene: dict, n: int, total: int) -> Image.Image:
    img = Image.new("RGB", (W, H), cards.BG)
    d = ImageDraw.Draw(img)
    d.text((72, 96), "CHIPZO", font=cards.font("bold", 40), fill=cards.ACCENT)
    counter = f"{n} / {total}"
    f = cards.font("regular", 34)
    d.text((W - 72 - d.textlength(counter, font=f), 100), counter, font=f, fill=cards.MUTED)

    big = scene["kind"] in ("hook", "cta")
    block = {
        "text": scene["text"],
        "kind": "bold" if big else "regular",
        "size": 78 if big else 62,
        "line_height": 100 if big else 84,
        "fill": cards.TEXT,
    }
    lines = cards.layout(d, [block], W - 160, top=240, bottom=H - 260)
    cards.paint_offset(d, lines, x=80)
    if lines:
        top = lines[0][3] - 24
        d.rectangle([(80, top - 40), (160, top - 32)], fill=cards.ACCENT)
    if scene["kind"] == "cta":
        tag = "@chipzostartup"
        tf = cards.font("bold", 46)
        d.text(((W - d.textlength(tag, font=tf)) / 2, H - 230), tag, font=tf, fill=cards.ACCENT)
    return img


def frames(scenes: list[dict]):
    """Yield raw RGB frames for the whole reel."""
    total = len(scenes)
    t0 = scenes[0]["start"]
    duration = scenes[-1]["end"] - t0
    bg = Image.new("RGB", (W, H), cards.BG)
    bases = [scene_image(s, i + 1, total) for i, s in enumerate(scenes)]
    for frame in range(int(duration * FPS)):
        t = t0 + frame / FPS
        idx = next((i for i, s in enumerate(scenes) if s["start"] <= t < s["end"]), total - 1)
        local = t - scenes[idx]["start"]
        img = bases[idx]
        if local < FADE:
            img = Image.blend(bg, img, max(0.0, local / FADE))
        else:
            img = img.copy()
        d = ImageDraw.Draw(img)
        done = (t - t0) / duration
        d.rectangle([(0, H - 14), (W, H)], fill=cards.PANEL)
        d.rectangle([(0, H - 14), (int(W * done), H)], fill=cards.ACCENT)
        yield img.tobytes()


def build(slug: str) -> Path:
    source = OUT / slug / "instagram_reel.txt"
    if not source.exists():
        raise RuntimeError(f"no reel script: {source}")
    scenes = parse_script(source.read_text(encoding="utf-8"))
    if len(scenes) < 3:
        raise RuntimeError(f"found only {len(scenes)} scene(s) in {source}")
    length = scenes[-1]["end"] - scenes[0]["start"]
    if not MIN_SECONDS <= length <= MAX_SECONDS:
        raise RuntimeError(f"{slug}: reel runs {length}s, outside {MIN_SECONDS}-{MAX_SECONDS}s")

    ffmpeg = find_ffmpeg()
    dest = REELS_DIR / slug
    dest.mkdir(parents=True, exist_ok=True)
    out = dest / "reel.mp4"
    tmp = dest / "reel.partial.mp4"

    cmd = [
        ffmpeg, "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "23",
        "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", str(tmp),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        assert proc.stdin is not None
        for raw in frames(scenes):
            proc.stdin.write(raw)
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("ffmpeg failed")
    except Exception:
        proc.kill()
        tmp.unlink(missing_ok=True)
        raise
    tmp.replace(out)  # only a finished file ever gets the real name
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Render Instagram Reel videos")
    ap.add_argument("--slug", help="content slug")
    ap.add_argument("--all", action="store_true", help="every slug with a reel script")
    args = ap.parse_args()

    if args.all:
        slugs = sorted(p.parent.name for p in OUT.glob("*/instagram_reel.txt"))
    elif args.slug:
        slugs = [args.slug]
    else:
        ap.error("give --slug or --all")

    failures = 0
    for slug in slugs:
        try:
            path = build(slug)
            print(f"{slug}: {path.stat().st_size // 1024} KB -> {path}")
        except Exception as e:  # keep going so one bad script does not block the rest
            failures += 1
            print(f"{slug}: FAILED - {e}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
