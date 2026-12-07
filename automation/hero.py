#!/usr/bin/env python3
"""Header picture for a blog post: a 1200x630 inline SVG in the Chipzo look.

The blog's cards and the top of every post use the post's own header picture.
The first posts got hand-drawn diagrams; this draws the same kind of picture for
every post automatically, from its title and tags alone.

The picture is deterministic: the same slug, title and tags always give the same
markup, so regenerating a post that already went out never changes it. It needs
no fonts, images or network access - it is plain SVG that Blogger stores as is.

    python automation/hero.py --slug clock-gating          # print one picture
    python automation/hero.py --preview preview.html       # gallery of every draft
"""

from __future__ import annotations

import argparse
import hashlib
import html as htmllib
import re
import sys
from pathlib import Path

W, H = 1200, 630
BG = "#082B55"
PANEL = "#07549B"
ACCENT = "#FF7900"
AMBER = "#5CB3FF"  # second trace colour
TEXT = "#FFFFFF"
MUTED = "#A9C3E3"

LEFT_X = 60  # text column
LEFT_W = 640
CX, CY = 950, 338  # chip centre
HALF = 95  # half the chip body
PIN = 20  # pin length
FONT = "Space Grotesk,Inter,Arial,sans-serif"

# Tags that describe every post, so they say nothing about this one.
GENERIC_TAGS = {"interview", "interview-prep", "vlsi", "freshers"}


def esc(text: str) -> str:
    return htmllib.escape(text, quote=True)


class Rng:
    """xorshift32 seeded from a string. Python's own `random` is not guaranteed to
    give the same numbers across versions, and these pictures must never change."""

    def __init__(self, seed: str) -> None:
        digest = hashlib.sha256(seed.encode("utf-8")).digest()
        self.state = int.from_bytes(digest[:4], "big") or 0x9E3779B9

    def next(self) -> int:
        x = self.state
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        self.state = x
        return x

    def below(self, n: int) -> int:
        return self.next() % n


# ------------------------------------------------------------------ text ----


# Where a long title with no dash can be cut: (text to look for, characters to drop).
SPLIT_POINTS = (
    (":", 1),
    (" that ", 1),
    (" and why ", 5),
    (" and how ", 5),
    (" why ", 1),
    (" which ", 1),
    (" and ", 5),
    (" from ", 1),
    (" without ", 1),
)


def split_title(title: str) -> tuple[str, str]:
    """'Clock Gating - The Cheapest Power Saving' -> headline and subtitle.

    Titles without a dash are cut at a natural joint when they are long, so the
    headline stays short enough to set large."""
    text = title.strip()
    parts = re.split(r"\s+[-–—]\s+", text, maxsplit=1)
    if len(parts) == 2 and parts[0].strip() and parts[1].strip():
        return parts[0].strip(), parts[1].strip()
    if len(text) > 36:
        low = text.lower()
        for needle, drop in SPLIT_POINTS:
            i = low.find(needle, 12)
            if 12 <= i <= len(text) - 12:
                return text[:i].strip(), text[i + drop :].strip()
    return text, ""


def wrap(text: str, size: int, max_w: int, k: float) -> list[str]:
    """Greedy word wrap using an average glyph width of k * size."""
    lines: list[str] = []
    cur = ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if not cur or len(trial) * size * k <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(text: str, sizes: tuple[int, ...], max_w: int, k: float, caps: tuple[int, ...]) -> tuple[int, list[str]]:
    """Largest size that wraps into few lines; prefer fewer lines over a bigger font."""
    for cap in caps:
        for size in sizes:
            lines = wrap(text, size, max_w, k)
            if len(lines) <= cap and all(len(line) * size * k <= max_w for line in lines):
                return size, lines
    size = sizes[-1]
    lines = wrap(text, size, max_w, k)
    if len(lines) > caps[-1]:
        lines = lines[: caps[-1]]
        lines[-1] = lines[-1].rstrip(" ,;:.") + "…"
    return size, lines


def topic_tags(tags: list[str]) -> list[str]:
    return [t for t in tags if t.lower() not in GENERIC_TAGS]


def label_size(lines: list[str]) -> int:
    """Font size that fits the longest line inside the die."""
    longest = max(1, max(len(line) for line in lines))
    return max(18, min(44, int(112 / (longest * 0.64))))


MIN_LABEL = 24  # smallest chip print size that still reads on a blog card

# Long tags that engineers shorten, so the chip can print them large.
SHORT_FORMS = {
    "verification": ["DV"],
    "physical-design": ["PD"],
    "floorplanning": ["FLOOR", "PLAN"],
    "standard-cell": ["STD", "CELL"],
    "electromigration": ["EM"],
    "coverage": ["COV"],
}


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _tag_lines(tag: str) -> list[str]:
    return SHORT_FORMS.get(tag.lower()) or tag.upper().split("-")[:2]


def _where(tag: str, text: str) -> int:
    """Where a tag shows up in already-normalised text: as whole words ('hold' in
    'hold time'), or as the initials of consecutive words ('cts' in 'clock tree
    synthesis'). Whole words only, so 'sta' does not match 'stage'. -1 if absent."""
    key = _norm(tag)
    if not key:
        return -1
    at = f" {text} ".find(f" {key} ")
    if at >= 0:
        return at
    words = text.split()
    if " " not in key and 2 <= len(key) <= 5:
        for i in range(len(words) - len(key) + 1):
            if "".join(word[0] for word in words[i : i + len(key)]) == key:
                return len(" ".join(words[:i])) + (1 if i else 0)
    return -1


def _versus(topics: list[str], title: str) -> list[str] | None:
    """'Setup Time vs Hold Time' -> ['SETUP', 'HOLD']: one word for each side, as long
    as each side has a tag of its own and the pair still prints large enough."""
    sides = re.split(r"\s+vs\.?\s+", split_title(title)[0], maxsplit=1, flags=re.I)
    if len(sides) != 2:
        return None
    left, right = _norm(sides[0]), _norm(sides[1])
    lines: list[str] = []
    for side, other in ((left, right), (right, left)):
        own = [t for t in topics if _where(t, side) >= 0 and _where(t, other) < 0 and len(_tag_lines(t)) == 1]
        if not own:
            return None
        lines.append(_tag_lines(min(own, key=lambda t: _where(t, side)))[0])
    if lines[0] == lines[1] or label_size(lines) < MIN_LABEL:
        return None
    return lines


def chip_label(tags: list[str], title: str, keyword: str) -> list[str]:
    """The word(s) printed on the chip. In order of preference:
    1. a 'X vs Y' title prints both sides;
    2. the first tag the title itself mentions, if it prints large enough to read
       (long ones use their short form: DV, PD, STD CELL);
    3. otherwise the shortest tag, which prints biggest."""
    topics = (topic_tags(tags) or ["vlsi"])[:5]
    pair = _versus(topics, title)
    if pair:
        return pair

    text = f"{_norm(title)} {_norm(keyword)}"
    mentioned = [(_where(t, text), -label_size(_tag_lines(t)), t) for t in topics]
    readable = [m for m in mentioned if m[0] >= 0 and -m[1] >= MIN_LABEL]
    if readable:
        return _tag_lines(min(readable)[2])

    def size_of(tag: str) -> int:
        return label_size(_tag_lines(tag))

    best_any = max(topics, key=size_of)
    if size_of(best_any) >= 35:
        return _tag_lines(best_any)
    in_title = [t for _, _, t in mentioned if _where(t, text) >= 0]
    return _tag_lines(max(in_title, key=size_of, default=best_any))


# ------------------------------------------------------------------- art ----


def chip_art(rng: Rng, label: list[str]) -> list[str]:
    out: list[str] = []
    for radius, opacity in ((170, 0.10), (228, 0.06)):
        out.append(
            f'<circle cx="{CX}" cy="{CY}" r="{radius}" fill="none" stroke="{ACCENT}" '
            f'stroke-width="2" opacity="{opacity}"/>'
        )

    def colour() -> tuple[str, float]:
        roll = rng.below(100)
        if roll < 58:
            return ACCENT, 0.95
        if roll < 85:
            return MUTED, 0.55
        return AMBER, 0.95

    def trace(points: list[tuple[int, int]]) -> None:
        stroke, opacity = colour()
        path = " ".join(f"{'M' if i == 0 else 'L'}{x} {y}" for i, (x, y) in enumerate(points))
        ex, ey = points[-1]
        out.append(
            f'<path d="{path}" fill="none" stroke="{stroke}" stroke-width="3" '
            f'stroke-linejoin="round" opacity="{opacity}"/>'
        )
        out.append(f'<circle cx="{ex}" cy="{ey}" r="6" fill="{BG}" stroke="{stroke}" stroke-width="3" opacity="{opacity}"/>')

    offsets = (-68, -34, 0, 34, 68)

    # Top and bottom: pins fan out sideways. Pins nearer the centre run higher, so
    # the traces on one side never cross each other.
    for sign in (-1, 1):  # -1 up, +1 down
        tip_y = CY + sign * (HALF + PIN)
        for side in (-1, 1):  # -1 left, +1 right
            for rank, off in enumerate((68, 34)):
                if rng.below(100) >= 86:
                    rng.next()
                    rng.next()
                    continue
                x = CX + side * off
                lane = 36 + rank * 40 + 8 * rng.below(3)
                avail = (x - 725) if side < 0 else (1172 - x)
                run = min(50 + 10 * rng.below(11), avail - 10)
                pts = [(x, tip_y), (x, tip_y + sign * lane), (x + side * run, tip_y + sign * lane)]
                if rng.below(100) < 50:
                    pts.append((x + side * run, tip_y + sign * (lane + 10 + 10 * rng.below(2))))
                trace(pts)
        if rng.below(100) < 90:  # the centre pin goes straight out
            trace([(CX, tip_y), (CX, tip_y + sign * (90 + 10 * rng.below(3)))])

    # Left and right: straight runs with a via at the end.
    for side, length_base in ((-1, 40), (1, 30)):
        tip_x = CX + side * (HALF + PIN)
        for off in offsets:
            if rng.below(100) >= 86:
                rng.next()
                continue
            length = length_base + 10 * rng.below(8)
            trace([(tip_x, CY + off), (tip_x + side * length, CY + off)])

    # Pins.
    for off in offsets:
        out.append(f'<rect x="{CX + off - 6}" y="{CY - HALF - PIN}" width="12" height="{PIN}" fill="{ACCENT}" opacity="0.9"/>')
        out.append(f'<rect x="{CX + off - 6}" y="{CY + HALF}" width="12" height="{PIN}" fill="{ACCENT}" opacity="0.9"/>')
        out.append(f'<rect x="{CX - HALF - PIN}" y="{CY + off - 6}" width="{PIN}" height="12" fill="{ACCENT}" opacity="0.9"/>')
        out.append(f'<rect x="{CX + HALF}" y="{CY + off - 6}" width="{PIN}" height="12" fill="{ACCENT}" opacity="0.9"/>')

    # Package, die and pin-1 marker.
    out.append(f'<rect x="{CX - HALF}" y="{CY - HALF}" width="{2 * HALF}" height="{2 * HALF}" rx="16" fill="{PANEL}" stroke="{ACCENT}" stroke-width="2.5"/>')
    size = label_size(label)
    die = min(2 * HALF - 24, max(124, int(max(len(line) for line in label) * size * 0.64) + 24))
    out.append(f'<rect x="{CX - die // 2}" y="{CY - die // 2}" width="{die}" height="{die}" rx="10" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity="0.35"/>')
    out.append(f'<circle cx="{CX - HALF + 16}" cy="{CY - HALF + 16}" r="5" fill="{AMBER}"/>')

    gap = int(size * 1.15)
    first = CY - (len(label) - 1) * gap // 2 + int(size * 0.34)
    for i, line in enumerate(label):
        out.append(
            f'<text x="{CX}" y="{first + i * gap}" font-size="{size}" font-weight="700" '
            f'fill="{TEXT}" text-anchor="middle">{esc(line)}</text>'
        )
    return out


def clock_wave(rng: Rng) -> list[str]:
    lo, hi = 582, 550
    x, level = 110, lo
    pts = [(x, level)]
    while x < 690:
        x = min(x + 40 + 10 * rng.below(5), 690)
        pts.append((x, level))
        if x < 690:
            level = hi if level == lo else lo
            pts.append((x, level))
    path = " ".join(f"{'M' if i == 0 else 'L'}{px} {py}" for i, (px, py) in enumerate(pts))
    return [
        f'<text x="{LEFT_X}" y="570" font-size="16" fill="{MUTED}" text-anchor="start">CLK</text>',
        f'<path d="{path}" fill="none" stroke="{MUTED}" stroke-width="3" stroke-linejoin="round" opacity="0.6"/>',
    ]


# ------------------------------------------------------------------- svg ----


def hero_svg(title: str, tags: list[str] | None = None, slug: str = "", keyword: str = "") -> str:
    tags = tags or []
    head, sub = split_title(title)
    rng = Rng(slug or title)
    parts: list[str] = [
        f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(title)}" '
        f'style="width:100%;height:auto;display:block;border-radius:12px" font-family="{FONT}">',
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
        f'<rect x="0" y="0" width="12" height="{H}" fill="{ACCENT}"/>',
    ]
    parts += chip_art(rng, chip_label(tags, title, keyword))

    parts.append(f'<text x="{LEFT_X}" y="70" font-size="20" fill="{ACCENT}" text-anchor="start">CHIPZO  /  VLSI</text>')

    size, lines = fit(head, (72, 64, 56, 50, 46, 42, 38), LEFT_W, 0.62, (2, 3))
    lh = int(size * 1.14)
    sub_size, sub_lines, sub_lh = 0, [], 0
    if sub:
        sub_size, sub_lines = fit(sub, (30, 28, 26, 24), LEFT_W, 0.56, (1, 2, 3))
        sub_lh = int(sub_size * 1.35)

    # Centre the headline + subtitle block between the label and the topic pills.
    gap = 30 if sub else 0
    block = len(lines) * lh + gap + len(sub_lines) * sub_lh
    top = 96 + max(0, (366 - block) // 2)
    y = top + int(size * 0.80)
    for line in lines:
        parts.append(f'<text x="{LEFT_X}" y="{y}" font-size="{size}" font-weight="700" fill="{TEXT}">{esc(line)}</text>')
        y += lh
    y += gap - lh + int(sub_size * 0.95) + 4
    for line in sub_lines:
        parts.append(f'<text x="{LEFT_X}" y="{y}" font-size="{sub_size}" fill="{MUTED}" text-anchor="start">{esc(line)}</text>')
        y += sub_lh

    x = LEFT_X
    for tag in topic_tags(tags)[:3]:
        text = tag.upper().replace("-", " ")
        width = int(len(text) * 16 * 0.64 + 34)
        if x + width > LEFT_X + LEFT_W:
            break
        parts.append(f'<rect x="{x}" y="478" width="{width}" height="34" rx="17" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity="0.8"/>')
        parts.append(f'<text x="{x + width // 2}" y="500" font-size="16" fill="{ACCENT}" text-anchor="middle">{esc(text)}</text>')
        x += width + 12

    parts += clock_wave(rng)
    parts.append(f'<text x="1140" y="600" font-size="18" fill="{MUTED}" text-anchor="end">chipzovlsi.blogspot.com</text>')
    parts.append("</svg>")
    return "".join(parts)


def hero_html(meta: dict) -> str:
    """The block that goes right under the post's <h1>."""
    svg = hero_svg(meta.get("title", ""), list(meta.get("tags") or []), meta.get("slug", ""), meta.get("keyword", ""))
    return f'<div class="post-hero" style="margin:0 0 24px">{svg}</div>'


# ------------------------------------------------------------------- cli ----


def _load_meta(path: Path) -> dict:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import repurpose  # noqa: PLC0415

    return repurpose.meta_for(path, path.read_text(encoding="utf-8"))


def main() -> int:
    from common import DRAFTS  # noqa: PLC0415

    ap = argparse.ArgumentParser(description="Draw a post header picture")
    ap.add_argument("--slug", help="print the picture for one draft")
    ap.add_argument("--preview", help="write a gallery page for every draft")
    args = ap.parse_args()

    drafts = sorted(Path(DRAFTS).glob("*.md"))
    if args.slug:
        for path in drafts:
            meta = _load_meta(path)
            if meta["slug"] == args.slug:
                print(hero_html(meta))
                return 0
        print(f"no draft with slug {args.slug}", file=sys.stderr)
        return 1
    if args.preview:
        cells = []
        for path in drafts:
            meta = _load_meta(path)
            cells.append(f'<figure style="margin:0"><figcaption style="color:#64748B;font:13px monospace;margin:0 0 6px">{esc(meta["slug"])}</figcaption>{hero_html(meta)}</figure>')
        page = (
            '<!doctype html><meta charset="utf-8"><title>hero preview</title>'
            '<body style="margin:0;padding:24px;background:#F5F8FC;display:grid;grid-template-columns:repeat(3,1fr);gap:22px">'
            + "".join(cells)
        )
        Path(args.preview).write_text(page, encoding="utf-8")
        print(f"wrote {args.preview} ({len(cells)} pictures)")
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
