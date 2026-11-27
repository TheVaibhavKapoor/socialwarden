"""Watches your social posts and tells you where to act this week."""

from __future__ import annotations

from collections import defaultdict
from datetime import date
from pathlib import Path

from . import core
from .core import Action

NAME = "socialwarden"
FILES = ("posts.csv",)
COLUMNS = ["date", "platform", "title", "format", "impressions", "likes", "comments", "shares"]


def rate(posts) -> float:
    seen = sum(p["impressions"] for p in posts)
    return 100 * sum(p["engagement"] for p in posts) / seen if seen else 0.0


def analyse(folder: Path, today: date):
    platforms = defaultdict(list)
    for row in core.read_csv(folder / "posts.csv", COLUMNS):
        when = core.as_date(row, "date")
        if when > today:
            continue
        platforms[row["platform"].lower()].append({
            "age": (today - when).days, "format": row["format"].lower(),
            "impressions": core.as_number(row, "impressions"),
            "engagement": sum(core.as_number(row, c) for c in ("likes", "comments", "shares"))})
    summary, actions = [], []
    for name, posts in sorted(platforms.items()):
        recent = [p for p in posts if p["age"] < 14]
        before = [p for p in posts if 14 <= p["age"] < 28]
        quiet = min(p["age"] for p in posts)
        summary.append(f"{name}: posts in 14 days: {len(recent)}, engagement {rate(recent):.1f}%")
        if quiet > 3:
            actions.append(Action(70 + min(quiet, 29), f"Publish on {name}", f"Last post was {quiet} days ago."))
        if len(recent) >= 2 and len(before) >= 2 and rate(before) > 0 and rate(recent) < 0.8 * rate(before):
            actions.append(Action(80, f"Review the drop on {name}",
                                  f"Engagement fell from {rate(before):.1f}% to {rate(recent):.1f}% "
                                  "between the last two 14-day periods."))
        formats = defaultdict(list)
        for post in posts:
            if post["age"] < 90 and post["format"]:
                formats[post["format"]].append(post)
        ranked = sorted(((rate(v), k, len(v)) for k, v in formats.items() if len(v) >= 2), reverse=True)
        if len(ranked) >= 2 and ranked[0][0] > ranked[-1][0]:
            top, bottom = ranked[0], ranked[-1]
            actions.append(Action(40, f"Try more {top[1]} posts on {name}",
                                  f"{top[0]:.1f}% engagement over {top[2]} posts, against {bottom[0]:.1f}% "
                                  f"for {bottom[1]} over {bottom[2]} (last 90 days; a small sample is only a hint)."))
    if not platforms:
        summary.append("No posts found.")
    return summary, actions


def write_demo(folder: Path, today: date) -> None:
    d = lambda n: core.days_ago(today, n)
    core.write_csv(folder / "posts.csv", COLUMNS, [
        [d(1), "linkedin", "Shipping notes", "text", 900, 18, 3, 1],
        [d(6), "linkedin", "Launch thread", "text", 1100, 20, 2, 1],
        [d(16), "linkedin", "Build in public", "carousel", 1500, 80, 14, 9],
        [d(22), "linkedin", "Lessons learned", "carousel", 1300, 66, 11, 6],
        [d(8), "youtube", "Demo walkthrough", "video", 600, 40, 5, 2],
        [d(19), "youtube", "Setup guide", "video", 700, 45, 8, 3],
    ])
