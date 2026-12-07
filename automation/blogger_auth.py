#!/usr/bin/env python3
"""One-time sign-in that produces the Blogger refresh token.

Run it yourself on your own machine (it opens a Google sign-in page):

    py -3 automation/blogger_auth.py --client-id <ID> --client-secret <SECRET>

Approve access with the Google account that owns the blog. The refresh token is
printed once. Paste it into the GitHub secret BLOGGER_REFRESH_TOKEN. Do not
commit it and do not share it: it can publish to the blog.

Uses the loopback redirect that Google allows for Desktop OAuth clients.
"""

from __future__ import annotations

import argparse
import http.server
import json
import secrets
import sys
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from channels.blogger_api import SCOPE, TOKEN_URL  # noqa: E402

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"


def main() -> int:
    ap = argparse.ArgumentParser(description="Get a Blogger OAuth refresh token")
    ap.add_argument("--client-id", required=True)
    ap.add_argument("--client-secret", required=True)
    ap.add_argument("--port", type=int, default=8765)
    args = ap.parse_args()

    redirect = f"http://127.0.0.1:{args.port}/"
    state = secrets.token_urlsafe(16)
    result: dict = {}

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            result.update({k: v[0] for k, v in q.items()})
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Done. You can close this tab and return to the terminal.")

        def log_message(self, *a):  # silence request logging
            pass

    server = http.server.HTTPServer(("127.0.0.1", args.port), Handler)
    url = AUTH_URL + "?" + urllib.parse.urlencode(
        {
            "client_id": args.client_id,
            "redirect_uri": redirect,
            "response_type": "code",
            "scope": SCOPE,
            "access_type": "offline",
            "prompt": "consent",  # forces a refresh token even on a repeat sign-in
            "state": state,
        }
    )
    print("Opening the Google sign-in page. If nothing opens, paste this into a browser:\n\n" + url + "\n")
    webbrowser.open(url)
    server.handle_request()
    server.server_close()

    if result.get("state") != state or "code" not in result:
        print(f"Sign-in did not complete: {result.get('error', 'no code returned')}")
        return 1

    body = urllib.parse.urlencode(
        {
            "code": result["code"],
            "client_id": args.client_id,
            "client_secret": args.client_secret,
            "redirect_uri": redirect,
            "grant_type": "authorization_code",
        }
    ).encode("utf-8")
    req = urllib.request.Request(TOKEN_URL, data=body, headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            tokens = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:  # noqa: BLE001
        print(f"Token exchange failed: {exc}")
        return 1

    refresh = tokens.get("refresh_token")
    if not refresh:
        print("Google returned no refresh token. Remove the app at myaccount.google.com/permissions and run again.")
        return 1
    print("Refresh token (store it as the GitHub secret BLOGGER_REFRESH_TOKEN):\n")
    print(refresh)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
