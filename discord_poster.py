"""
Format the digest and POST it to Discord via webhook.
Discord webhooks accept JSON with "content" (max 2000 chars) or "embeds".
"""
import os
import requests

# Discord content limit; we'll truncate or split if needed
MAX_CONTENT_LENGTH = 2000


def _reddit_url(permalink):
    """Turn relative permalink into full URL."""
    if not permalink:
        return ""
    return permalink if permalink.startswith("http") else f"https://old.reddit.com{permalink}"


def format_digest(digest):
    """
    Build a single Discord message string from the digest.
    Uses Discord markdown: **bold**, [text](url).
    """
    lines = ["**r/Kosovo Daily Digest**", ""]

    top = digest.get("top_by_score") or []
    if top:
        lines.append("**Top posts by upvotes**")
        for i, p in enumerate(top, 1):
            flair = f" [{p.get('flair')}]" if p.get("flair") else ""
            url = _reddit_url(p.get("permalink", ""))
            title = (p.get("title") or "").replace("]", "")  # avoid breaking markdown
            lines.append(f"{i}. **{title}**{flair}")
            lines.append(f"   ↑ {p.get('score', 0)} | 💬 {p.get('num_comments', 0)} | [link]({url})")
            lines.append("")
        lines.append("")

    most = digest.get("most_comments")
    if most:
        lines.append("**Most discussed**")
        flair = f" [{most.get('flair')}]" if most.get("flair") else ""
        url = _reddit_url(most.get("permalink", ""))
        title = (most.get("title") or "").replace("]", "")
        lines.append(f"**{title}**{flair}")
        lines.append(f"↑ {most.get('score', 0)} | 💬 {most.get('num_comments', 0)} | [link]({url})")

    text = "\n".join(lines).strip()
    if len(text) > MAX_CONTENT_LENGTH:
        text = text[: MAX_CONTENT_LENGTH - 3] + "..."
    return text


def post_to_discord(content, webhook_url=None):
    """
    POST content to Discord webhook. webhook_url defaults to DISCORD_WEBHOOK_URL env var.
    """
    url = webhook_url or os.environ.get("DISCORD_WEBHOOK_URL")
    if not url:
        raise ValueError("DISCORD_WEBHOOK_URL not set (env or argument)")

    payload = {"content": content}
    response = requests.post(url, json=payload, timeout=10)
    response.raise_for_status()
    return response
