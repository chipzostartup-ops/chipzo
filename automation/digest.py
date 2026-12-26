#!/usr/bin/env python3
"""The Monday weekly digest.

Why this is its own module: a digest that is written once at queue-build time
carries guessed URLs for anything not yet published. Blogger only reveals a
post's real address after it goes live, so the digest must be rebuilt moments
before it is sent. Both the builder and the dispatcher need that logic, and
`queue` would shadow the stdlib module of the same name if run_daily imported
it directly.
"""

from __future__ import annotations

import sys
from html import escape
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import OUT, load_config, parse_dt, read_json, write_text  # noqa: E402

QUEUE_PATH = Path(__file__).resolve().parent / "state" / "queue.json"


def article_url(slug: str, cfg: dict) -> str:
    """The real Blogger URL once links.py has learned it, otherwise a best guess."""
    try:
        from links import cached

        url = cached(slug)
    except Exception:  # noqa: BLE001 - never block a send on link lookup
        url = None
    return url or f"{cfg['brand']['site'].rstrip('/')}/{slug}.html"


def render(day: date, week: list[dict], cfg: dict) -> str:
    brand = cfg["brand"]
    count = len(week)
    plural = "" if count == 1 else "s"

    bullets = "\n".join(
        f"- **[{m['title']}]({article_url(m['slug'], cfg)})** — {m.get('hook', '').strip()}"
        for m in week
    )
    first = week[0]
    site = brand["site"].rstrip("/")

    return f"""Subject: This week on Chipzo: {count} VLSI idea{plural} worth five minutes
Preview: {first.get('hook', '').strip()[:120]}

Hi,

{count} new article{plural} on the blog this week:

{bullets}

Start here: [{first['title']}]({article_url(first['slug'], cfg)})

Everything ever published: [{site}]({site})

— {brand['name']}
{brand['tagline']}

---

Reply STOP to unsubscribe."""


LOGO = (
    "https://blogger.googleusercontent.com/img/a/AVvXsEiL6F_Ox0bhiDAkkBISvojwiBT_cMVhsQ2_cQz6odBOQjX4ENyDBa58H7GMhoeecY2jA7zUJiIw74-R7JFYc2quxT5pKmEAhFGVn0orn-"
    "8LZmcpA_B1tI84Q351knfEorNELBZgplADXqumzalKBxcoR4k1ybBfBznkTUXkFs0AYFyP3MBpWM7oQVLLo1g=s360"
)


def render_html(week: list[dict], cfg: dict, day: date | None = None) -> str:
    """The designed version of the digest.

    Tables and inline styles only, because mail apps (Outlook above all) drop
    everything else.
    """
    brand = cfg["brand"]
    site = escape(brand["site"].rstrip("/"))
    count = len(week)
    plural = "" if count == 1 else "s"
    when = f"{day.day} {day:%B %Y}" if day else ""
    font = "font-family:Inter,'Segoe UI',Arial,sans-serif;"
    table = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"'

    cards = []
    for number, m in enumerate(week, start=1):
        url = escape(article_url(m["slug"], cfg))
        title, _, subtitle = m["title"].partition(" - ")
        sub_html = (
            f'<div style="margin:4px 0 0;font-size:14px;line-height:1.5;color:#07549B">{escape(subtitle)}</div>'
            if subtitle else ""
        )
        cards.append(
            f'{table} style="margin:0 0 16px;border:1px solid #e3e8ef;border-radius:10px"><tr>'
            f'<td style="padding:22px 24px;{font}">'
            f'<div style="font-size:11px;font-weight:700;letter-spacing:1.5px;color:#C2500F">ARTICLE {number:02d}</div>'
            f'<a href="{url}" style="display:block;margin:8px 0 0;font-size:19px;line-height:1.35;font-weight:700;'
            f'color:#0B2A4A;text-decoration:none">{escape(title)}</a>{sub_html}'
            f'<div style="margin:12px 0 18px;font-size:14px;line-height:1.7;color:#4B5563">'
            f'{escape(m.get("hook", "").strip())}</div>'
            f'<a href="{url}" style="display:inline-block;padding:11px 22px;border-radius:6px;background:#07549B;'
            f'color:#ffffff;font-size:14px;font-weight:600;text-decoration:none">Read the article &rarr;</a>'
            "</td></tr></table>"
        )

    return (
        f'<div style="display:none;max-height:0;overflow:hidden">{escape(week[0].get("hook", "").strip()[:120])}</div>'
        f'{table} style="background:#F2F5F9"><tr><td align="center" style="padding:28px 12px">'
        f'{table} style="max-width:600px;background:#ffffff;border-radius:12px;border-top:6px solid #F26B1D">'
        f'<tr><td align="center" style="padding:22px 24px 16px">'
        f'<img src="{LOGO}" alt="{escape(brand["name"])}" width="200" style="display:block;width:200px;height:auto"></td></tr>'
        f'<tr><td style="padding:30px 32px;background:#0B2A4A;{font}">'
        f'<div style="font-size:11px;font-weight:700;letter-spacing:2px;color:#FFA266">WEEKLY VLSI BRIEF'
        f'{" &middot; " + when.upper() if when else ""}</div>'
        f'<div style="margin-top:10px;font-size:26px;line-height:1.3;font-weight:700;color:#ffffff">'
        f'{count} new article{plural} to sharpen your VLSI basics</div></td></tr>'
        f'<tr><td style="padding:28px 32px 8px;{font}">'
        '<div style="margin:0 0 22px;font-size:15px;line-height:1.7;color:#1F2937">Hello,<br>'
        'Here is what we published this week. Each article explains one idea in plain language, '
        'with the interview angle in mind.</div>'
        + "".join(cards)
        + f'{table} style="margin:8px 0 22px;background:#FFF5EE;border-radius:10px"><tr>'
        f'<td style="padding:16px 20px;{font}font-size:14px;line-height:1.7;color:#7A3A10">'
        '<b>Have a question?</b> Reply to this email and tell us what you want explained next.</td></tr></table>'
        f'<div style="text-align:center;margin:0 0 24px"><a href="{site}" style="font-size:14px;font-weight:600;'
        'color:#07549B;text-decoration:none">Browse all articles &rarr;</a></div>'
        "</td></tr></table></td></tr></table>"
    )


def write(day: date, week: list[dict], cfg: dict) -> str | None:
    """Write content/out/_digest/<date>.md. Returns a ROOT-relative path."""
    if not week:
        return None
    week = sorted(week, key=lambda m: m.get("date", ""))
    path = OUT / "_digest" / f"{day.isoformat()}.md"
    write_text(path, render(day, week, cfg))
    write_text(path.with_suffix(".html"), render_html(week, cfg, day))
    return path.relative_to(OUT.parent.parent).as_posix()


def refresh(day: date, cfg: dict | None = None) -> str | None:
    """Rebuild one digest from the live queue, so links point at real URLs."""
    cfg = cfg or load_config()
    queue = read_json(QUEUE_PATH, {}) or {}

    post_day: dict[str, date] = {}
    for item in queue.get("items", []):
        if item.get("platform") == "blog":
            post_day[item["slug"]] = parse_dt(item["scheduled_at"]).date()

    manifests: dict[str, dict] = {}
    for path in OUT.glob("*/manifest.json"):
        m = read_json(path, {})
        if isinstance(m, dict) and m.get("slug"):
            manifests[m["slug"]] = m

    week = [
        manifests[slug]
        for slug, when in post_day.items()
        if slug in manifests and day - timedelta(days=6) <= when <= day
    ]
    return write(day, week, cfg)
