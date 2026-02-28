"""
r/Kosovo Daily Digest — run the full pipeline:
1. Fetch top posts from r/kosovo (2h+ old)
2. Build digest (top by score + most comments)
3. Post to Discord via webhook
"""
import os
import sys

# Load .env when running locally (GitHub Actions will use secrets, not .env)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from reddit_fetcher import fetch_posts
from digest import build_digest
from discord_poster import format_digest, post_to_discord


def main():
    if not os.environ.get("DISCORD_WEBHOOK_URL"):
        print("Error: Set DISCORD_WEBHOOK_URL in .env or environment.", file=sys.stderr)
        sys.exit(1)

    print("Fetching r/kosovo top posts...")
    posts = fetch_posts()
    print(f"Found {len(posts)} posts at least 2 hours old.")

    if not posts:
        print("No posts to digest. Skipping Discord post.")
        return

    digest = build_digest(posts)
    content = format_digest(digest)
    print("Posting to Discord...")
    post_to_discord(content)
    print("Done.")


if __name__ == "__main__":
    main()
