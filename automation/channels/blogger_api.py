#!/usr/bin/env python3
"""Publish to Blogger through the API so a post can carry labels.

Post-by-email cannot set labels. This path needs a one-time OAuth setup (see
automation/blogger_auth.py). Everything is optional: when the credentials are
missing or the token is rejected, blogger.send_post falls back to email and the
post still goes out, just without labels.

Stdlib only, like the rest of the toolkit.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

TOKEN_URL = "https://oauth2.googleapis.com/token"
API = "https://www.googleapis.com/blogger/v3"
SCOPE = "https://www.googleapis.com/auth/blogger"
DEFAULT_BLOG_ID = "3633779812501454660"


def settings(cfg: dict) -> dict:
    return cfg.get("blogger_api", {}) or {}


def configured(cfg: dict) -> bool:
    s = settings(cfg)
    return all(s.get(k) for k in ("client_id", "client_secret", "refresh_token"))


def _post_json(url: str, payload: dict, headers: dict, timeout: int = 45) -> dict:
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json", **headers}
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def access_token(cfg: dict) -> str:
    """Trade the long-lived refresh token for a one-hour access token."""
    s = settings(cfg)
    body = urllib.parse.urlencode(
        {
            "client_id": s["client_id"],
            "client_secret": s["client_secret"],
            "refresh_token": s["refresh_token"],
            "grant_type": "refresh_token",
        }
    ).encode("utf-8")
    req = urllib.request.Request(TOKEN_URL, data=body, headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            token = json.loads(resp.read().decode("utf-8")).get("access_token")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"Blogger token refresh rejected ({exc.code}): {detail}") from exc
    except (urllib.error.URLError, OSError) as exc:
        raise RuntimeError(f"Blogger token refresh failed: {exc}") from exc
    if not token:
        raise RuntimeError("Blogger token refresh returned no access token")
    return token


def insert(token: str, title: str, html_body: str, labels: list[str], cfg: dict) -> dict:
    """Create and publish a post. Raises RuntimeError on any API error."""
    blog_id = settings(cfg).get("blog_id") or DEFAULT_BLOG_ID
    payload = {"kind": "blogger#post", "title": title, "content": html_body}
    if labels:
        payload["labels"] = list(labels)
    try:
        return _post_json(f"{API}/blogs/{blog_id}/posts/", payload, {"Authorization": f"Bearer {token}"})
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:400]
        raise RuntimeError(f"Blogger API insert failed ({exc.code}): {detail}") from exc
    except (urllib.error.URLError, OSError) as exc:
        raise RuntimeError(f"Blogger API insert failed: {exc}") from exc
