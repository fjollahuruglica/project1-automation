# r/Kosovo Daily Digest

Scrapes **r/kosovo** daily and posts a digest of the best posts to Discord.

## Pipeline

1. **Fetch** — Top posts from r/kosovo via Reddit’s public JSON (`old.reddit.com/r/kosovo/top.json?t=day`), no API key.
2. **Filter** — Only posts at least 2 hours old (so votes have settled).
3. **Digest** — Top 5 by upvotes + the post with most comments.
4. **Post** — Formatted digest sent to Discord via webhook.
5. **Schedule** — Runs daily via GitHub Actions cron (default 12:00 UTC).

## Local setup

1. **Clone and install**

   ```bash
   cd project1-automation
   pip install -r requirements.txt
   ```

2. **Discord webhook**

   - In your Discord server: **Server Settings → Integrations → Webhooks → New Webhook**.
   - Copy the webhook URL.

3. **Configure**

   ```bash
   cp .env.example .env
   # Edit .env and set DISCORD_WEBHOOK_URL to your webhook URL
   ```

4. **Run once**

   ```bash
   python main.py
   ```

## GitHub Actions (daily run)

1. Push this repo to GitHub.
2. In the repo: **Settings → Secrets and variables → Actions**.
3. Add a secret: `DISCORD_WEBHOOK_URL` = your Discord webhook URL.
4. The workflow runs on the schedule (see `.github/workflows/daily-digest.yml`). You can also trigger it manually from the **Actions** tab (**Run workflow**).

## Files

| File | Role |
|------|------|
| `main.py` | Entry point: fetch → digest → post to Discord |
| `reddit_fetcher.py` | Fetches r/kosovo top (day), filters posts ≥ 2h old |
| `digest.py` | Picks top by score + most comments |
| `discord_poster.py` | Formats digest and POSTs to Discord webhook |
| `.github/workflows/daily-digest.yml` | Cron job to run the digest daily |

## Stretch goals (from spec)

- Include most upvoted / most downvoted comment per top post
- Track trends over time (e.g. politics vs memes)
- Weekly “best of” compilation
- Configurable filters (min upvotes, min age, exclude flairs)
