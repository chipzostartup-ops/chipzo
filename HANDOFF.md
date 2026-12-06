# Chipzo — Handoff to Claude

Read this first. It is the complete state of the project and what to do next.
Everything here is operational: nothing is theoretical, nothing is planned but
unbuilt except the growth work at the end.

---

## 1. What Chipzo is

Chipzo is a VLSI / semiconductor education brand for Indian engineering students
and freshers. The promise in one line: **"VLSI, explained without the
gatekeeping."** No hype, no course-selling. Every article answers a question an
interviewer actually asks, in plain English.

The product is a publishing machine: one article becomes a blog post, a Telegram
broadcast, a LinkedIn post, a Threads post and an Instagram carousel — with no
manual work and no paid tools.

**Live properties**

| Property | Where |
|---|---|
| Blog | https://chipzovlsi.blogspot.com |
| Telegram | Chipzo channel (164+ subscribers) |
| LinkedIn | Chipzo company page |
| Threads | https://www.threads.com/@chipzostartup |
| Instagram | https://www.instagram.com/chipzostartup |
| Repo | https://github.com/chipzostartup-ops/chipzo (public) |
| Local checkout | `D:\ai\chipzo` |

---

## 2. What is already working

Verified in production, not assumed:

- **3 articles posted every day**, at 00:00, 08:00 and 16:00 IST.
- **Every drop publishes to all five channels at the same time**: blog,
  Telegram, LinkedIn, Threads, Instagram carousel.
- Daily GitHub Actions runs are green (runs #49–#56 and counting). No failed
  queue rows.
- Blog posts are live with real URLs, e.g.
  `https://chipzovlsi.blogspot.com/2026/12/fifo-depth-calculation-formula.html`
- Instagram carousels render locally as 1080×1350 PNG slides and publish through
  Buffer as real carousel posts.
- Content supply: 39 drafts, scheduled through **2026-12-12** with a weekly job
  that adds 21 more.
- Zero cost. Every channel is on a free tier.

---

## 3. How the machine works

```
content/drafts/*.md                one article, YAML front matter + prose
        │
        ├─ automation/repurpose.py  builds 10 platform variants per article
        │        │                  blog.html, telegram.md, linkedin.txt,
        │        │                  threads.txt, instagram_carousel.txt, ...
        │        └─ content/out/<slug>/
        │        (blog.html gets a header picture from automation/hero.py:
        │         drawn from title + tags, same output every run;
        │         `hero: off` in a draft's front matter skips it)
        │
        ├─ automation/cards.py      renders instagram_carousel.txt to PNG slides
        │        └─ content/cards/<slug>/slide-N.png   (must be committed)
        │
        └─ automation/queue.py      builds the schedule
                 ├─ build           one row per article × platform
                 ├─ pace            lays rows onto 8-hour slots
                 └─ reschedule      shifts the backlog forward

automation/state/queue.json        the single source of truth, committed to git
        │
        └─ automation/run_daily.py publishes every row whose time has passed
                 ├─ blog              Blogger "post by email" over SMTP
                 ├─ telegram          Bot API sendMessage
                 ├─ linkedin          Buffer GraphQL
                 ├─ threads           Buffer GraphQL
                 ├─ instagram_carousel Buffer GraphQL (carousel of images)
                 └─ email             Monday digest over Gmail SMTP
```

`queue.json` is the memory. It records `sent`, `pending`, `failed`, `skipped`
and the real `sent_at`. If you lose it you lose the record of what is published.
**Always commit it** with `git add -f automation/state/queue.json`.

### The publishing contract

- Slots are **00:00 / 08:00 / 16:00 IST**. Cron is `35 2,10,18 * * *` UTC,
  five minutes after each slot.
- A due row is published immediately (`shareNow`), never queued into Buffer's
  own slots. That is what keeps an 8-hour rhythm exact.
- One article fills exactly one slot. 3 articles/day = 21/week.
- Never republish a row that is already `sent`.
- Channels with no live connection are marked `skipped`, not left overdue.

---

## 4. Access and credentials

You have full access to the repository. The live credentials are **not** in the
repo (it is public) — they are GitHub Actions repository secrets, and a copy
lives on the owner's machine in `D:\ai\chipzo\automation\config.json`
(gitignored).

Repository secrets in `chipzostartup-ops/chipzo`:

| Secret | Powers |
|---|---|
| `BLOGGER_EMAIL` | Blogger post-by-email address |
| `SMTP_HOST` `SMTP_PORT` `SMTP_USER` `SMTP_PASSWORD` `SMTP_FROM` | Gmail SMTP for Blogger and the digest |
| `TELEGRAM_BOT_TOKEN` `TELEGRAM_CHAT_ID` | Telegram channel |
| `BUFFER_API_KEY` | LinkedIn, Threads, Instagram |
| `SUBSCRIBERS_CSV` | Weekly digest list (never commit this) |

Accounts: a dedicated Gmail (`chipzostartup@gmail.com`, 16-char app password),
a Telegram bot, Buffer on the free plan (3 channels: LinkedIn, Threads,
Instagram), Blogger on the same Google account.

**Hard rule:** never write a credential into a file in this repo, never echo a
secret into a commit, and never paste `config.json` into an issue or PR.

Local commands use `py -3`. Bare `python` is a Windows Store stub and will fail.

---

## 5. Day-to-day operation

Normally: nothing. GitHub Actions publishes three times a day on its own.

To check health:

```powershell
py -3 automation\run_daily.py --dry-run      # what is due, what is manual
py -3 automation\queue.py list               # next items
py -3 automation\dashboard.py                # visual dashboard
```

To recover after a missed window (a GitHub outage, a week away):

```powershell
py -3 automation\queue.py build --per-week 7
py -3 automation\queue.py pace --every-hours 8
git add -f automation/state/queue.json
```

To add content:

```powershell
py -3 automation\repurpose.py --all --force
py -3 automation\cards.py --all
py -3 automation\queue.py build --per-week 7
py -3 automation\queue.py pace --every-hours 8
git add content/drafts content/cards
git add -f automation/state/queue.json
```

Two scheduled jobs keep it supplied (OpenCode automations on the owner's
machine):

- **Weekly content batch** — Sundays 05:00 IST. Writes 21 articles, renders
  cards, re-paces, commits and pushes.
- **Drop verification** — one-off checks that a slot actually published.

---

## 6. Gotchas that cost real days

Read these before changing anything.

1. **`config.json` is untracked.** CI falls back to `config.example.json` and
   fills in from environment variables. If you add a new setting, add it to
   `config.example.json` and to the workflow `env`, or CI will silently use the
   default. This exact bug killed publishing for twelve days.
2. **A missing secret degrades silently.** The `Check secrets` step reports it;
   a green run does not mean everything published. Check the queue's `sent`
   rows, not the run colour.
3. **Card images must be committed before the slot.** Buffer fetches them from
   `raw.githubusercontent.com/chipzo/.../content/cards/<slug>/slide-N.png`.
   If the commit has not propagated, the Instagram post fails.
4. **Blogger reveals the real URL only after publishing.** `run_daily.py`
   calls `links.sync()` and waits up to two minutes, then regenerates the
   platform files so social posts carry the true link.
5. **`build` preserves the `scheduled_at` of rows it has already seen.** It will
   not move a stale backlog. Use `pace`.
6. **Buffer free plan** allows 10 queued posts per channel. Because due drops
   use `shareNow`, the queue never fills. Keep it that way.
7. **A hole in the rhythm is silent.** A missed slot just means the next drop is
   late; every run still looks green. `queue.py pace` now prints a warning when
   the gap since the last drop exceeds the interval. Close a hole with
   `py -3 automation\run_daily.py --catchup 5` (five rows = one article on all
   five channels), then commit `queue.json`.
8. Windows: `Set-Content -Encoding UTF8` writes a BOM that breaks `json.load`.
   Use Python to write JSON. PowerShell renders UTF-8 em dashes as mojibake;
   trust Python, not the console.
9. `.buffer-key` and `automation/config.json` are gitignored. Keep them that
   way.

---

## 7. Where it stands, honestly

Working: the machine, the cadence, all five channels, content to Dec 12.

Not yet done:

- **Facebook and X are not connected.** Buffer's free plan is full with
  LinkedIn, Threads and Instagram. Facebook needs a Page token (free); X needs a
  paid API tier, so it stays out.
- **No audience growth loop.** Publishing is solved. Distribution beyond the
  existing followers is not: no cross-linking between platforms, no repurposing
  into short video, no community participation.
- **No measurement.** Nothing tracks follower growth, click-through to the blog,
  or which article titles perform. This is the biggest gap.
- **One failed Instagram post from June** ("Why was your resume not
  shortlisted?") is still sitting in Buffer's error list. Delete it.
- **The weekly batch is untested at 21 articles.** If it fails, supply runs out
  on Dec 12.

---

## 8. The growth plan

The engine is done. Growth is now the only job. Work in this order.

### Phase 1 — protect supply and prove reliability (this week)

1. Confirm the Sunday batch actually produces 21 articles. If it fails, write
   them yourself in batches of 7 and commit with cards.
2. Verify three consecutive days where all five channels report `sent`.
3. Clear the stale Buffer error post.
4. ~~Add a 7-day completion rate to `dashboard.py`~~ **Done.** The dashboard has a
   Health row (7-day completion, hours since last drop, overdue, runway in days)
   and `dashboard.py` prints the same line, which CI shows in its log.

### Phase 2 — widen distribution (free only)

5. Connect the Facebook page through Buffer if a slot frees up, otherwise post
   there with the existing `facebook.txt` via the Graph API (free Page token).
6. Turn the best carousels into 30-second vertical videos for Instagram Reels
   and YouTube Shorts. `instagram_reel.txt` already exists; the missing piece is
   rendering.
7. Add a canonical back-link: every social post should end with the blog URL,
   and the blog should link to the Telegram channel. Right now the platforms do
   not feed each other.

### Phase 3 — measure, then double down

8. Track weekly: followers per platform, blog pageviews, Telegram joins,
   digest subscriptions. Put the numbers in `dashboard.py`.
9. Rank articles by engagement. Write more of the top three topics, fewer of the
   bottom three. The library is large enough now for a real signal.
10. Build the interview-question bank into the lead magnet it was meant to be:
    `content/pages` plus the Google Form signup, with the digest as the hook.

### Phase 4 — compound

11. Republish the best 20 articles as a free PDF and offer it for a Telegram
    join. That converts reach into an owned audience.
12. One weekly "ask me anything" thread on Telegram and Threads, driven by the
    week's articles. Cheap, and it turns readers into a community.
13. Only after that, consider monetisation worth the trust: a paid mock-interview
    pack or a sponsor slot. Do not put ads on a brand built on "no gatekeeping".

### Guardrails

- Never publish a claim about the semiconductor industry you cannot source.
- Never let a platform's character limit silently cut a sentence mid-word;
  `buffer.py` has `trim()` for exactly this.
- Never trade the 8-hour rhythm for volume. Reliability is the brand.
- Keep every channel free. The whole system costs nothing today; keep it that
  way until revenue exists.

---

## 9. First hour checklist for Claude

1. `git pull` and read `automation/queue.py`, `automation/run_daily.py`,
   `automation/channels/buffer.py`.
2. `py -3 automation\run_daily.py --dry-run` — confirm five live channels and
   the next three drops.
3. Check the last five Actions runs and the `sent` rows in `queue.json`.
4. Confirm content extends past the next batch date; if not, write articles.
5. Then start Phase 1, item 4: make health measurable.
