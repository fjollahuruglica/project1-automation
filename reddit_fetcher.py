"""
Fetch posts from r/kosovo via Reddit's public JSON API (no API key required).
Filters to only posts at least MIN_AGE_HOURS old so votes have settled.
"""
import time
import requests

# Reddit's public JSON endpoint - no auth needed
REDDIT_TOP_JSON = "https://old.reddit.com/r/kosovo/top.json"
MIN_AGE_HOURS = 2
SECONDS_PER_HOUR = 3600
# Ask for enough posts so we have plenty after filtering by age
LIMIT = 100


def fetch_posts():
    """
    Fetch top posts from r/kosovo for the last day.
    Returns list of post dicts with: id, title, score, num_comments, created_utc, flair, permalink, url.
    """
    params = {"t": "day", "limit": LIMIT}
    headers = {"User-Agent": "r/kosovo-daily-digest/1.0 (automation)"}

    response = requests.get(REDDIT_TOP_JSON, params=params, headers=headers, timeout=15)
    response.raise_for_status()
    data = response.json()

    if data.get("kind") != "Listing" or "data" not in data:
        raise ValueError("Unexpected Reddit API response shape")

    children = data["data"].get("children", [])
    now = time.time()
    cutoff = now - (MIN_AGE_HOURS * SECONDS_PER_HOUR)
    posts = []

    for item in children:
        if item.get("kind") != "t3":
            continue
        d = item["data"]
        created = d.get("created_utc", 0)
        if created < cutoff:
            posts.append({
                "id": d.get("id"),
                "title": d.get("title", ""),
                "score": d.get("score", 0),
                "num_comments": d.get("num_comments", 0),
                "created_utc": created,
                "flair": d.get("link_flair_text") or "",
                "permalink": d.get("permalink", ""),
                "url": d.get("url", ""),
            })

    return posts
