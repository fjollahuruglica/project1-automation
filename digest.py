"""
Build the daily digest: top posts by upvotes and the post with most comments.
"""
TOP_BY_SCORE = 5
# Include the single post with most comments (if not already in top by score)
INCLUDE_MOST_COMMENTS = True


def build_digest(posts):
    """
    From a list of post dicts (id, title, score, num_comments, flair, permalink, url),
    return a digest dict with:
      - top_by_score: list of up to TOP_BY_SCORE posts, sorted by score desc
      - most_comments: single post with highest num_comments (or None if empty)
    """
    if not posts:
        return {"top_by_score": [], "most_comments": None}

    by_score = sorted(posts, key=lambda p: p["score"], reverse=True)
    top_by_score = by_score[:TOP_BY_SCORE]

    by_comments = sorted(posts, key=lambda p: p["num_comments"], reverse=True)
    most_comments_post = by_comments[0] if by_comments else None

    # If most-comments post is already in top_by_score, we still show it in both sections
    # (optionally we could skip it in "most comments" to avoid duplication - keeping it for clarity)
    return {
        "top_by_score": top_by_score,
        "most_comments": most_comments_post,
    }
