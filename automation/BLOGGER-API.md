# Blogger labels via the API (optional)

Post-by-email cannot set labels. With these three GitHub secrets the daily run
creates the blog post through the Blogger API instead and sets its labels from
the draft's `tags` (rules in `automation/labels.py`). Without them nothing
changes: posts go by email, unlabelled.

If the token is ever rejected, the run falls back to email for that post, so a
bad token never stops publishing; it only drops the labels. An API insert that
fails after the token worked is reported as a failed row and retried next run
(it is not re-sent by email, to avoid a duplicate post).

## One-time setup

1. https://console.cloud.google.com -> create a project -> **APIs & Services ->
   Library -> Blogger API v3 -> Enable**.
2. **OAuth consent screen**: user type External, add yourself as a test user.
3. **Publish the app** (Publishing status -> "In production"). Apps left in
   "Testing" get refresh tokens that expire after 7 days, which would silently
   remove labels from new posts every week. Google may show an "unverified app"
   warning at sign-in; that is expected for a personal app.
4. **Credentials -> Create credentials -> OAuth client ID -> Desktop app.**
   Note the client ID and client secret.
5. On your own machine:

   ```powershell
   py -3 automation/blogger_auth.py --client-id <ID> --client-secret <SECRET>
   ```

   Sign in with the Google account that owns the blog and approve. The refresh
   token is printed once.
6. GitHub repo -> Settings -> Secrets and variables -> Actions, add:
   `BLOGGER_CLIENT_ID`, `BLOGGER_CLIENT_SECRET`, `BLOGGER_REFRESH_TOKEN`.

Never commit these values. The blog ID defaults to this blog; set
`BLOGGER_BLOG_ID` only if it ever changes.

## Checking it worked

After the next run, the new post should appear in
`https://chipzovlsi.blogspot.com/feeds/posts/summary/-/<Label>`. The run log
prints "Blogger API unavailable..." if it had to fall back to email.
