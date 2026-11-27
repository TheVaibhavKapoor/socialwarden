"""Watches your social posts and tells you where to act this week."""

from __future__ import annotations

from collections import defaultdict
from datetime import date
from pathlib import Path

from . import core
from .core import Action, Field, Table

NAME = "socialwarden"
COLOUR = "#ec4899"
TABLES = (Table("posts.csv", (
    Field("date", "publish date", "date", True, ("Published Date", "Post Date", "Publish Time", "Created Date")),
    Field("platform", "linkedin, youtube, x and so on", required=True, aliases=("Network", "Channel")),
    Field("title", "post title", aliases=("Post Title", "Caption", "Video Title", "Text")),
    Field("format", "text, video, carousel and so on", aliases=("Post Type", "Type", "Content Type")),
    Field("impressions", "times shown", "number", aliases=("Views", "Reach")),
    Field("likes", "likes or reactions", "number", aliases=("Reactions",)),
    Field("comments", "comments or replies", "number", aliases=("Replies",)),
    Field("shares", "shares or reposts", "number", aliases=("Reposts", "Retweets")),
)),)
DEFAULTS = {"quiet_days": 3, "drop_percent": 20, "period_days": 14}


def by_platform(folder: Path, today: date):
    platforms = defaultdict(list)
    for row in core.read_table(folder, TABLES[0]):
        days = core.age(today, row["date"])
        if days < 0:
            continue
        platforms[row["platform"].lower()].append({
            "age": days, "format": row["format"].lower(), "impressions": float(row["impressions"] or 0),
            "engagement": sum(float(row[c] or 0) for c in ("likes", "comments", "shares"))})
    return platforms


def rate(posts) -> float:
    seen = sum(p["impressions"] for p in posts)
    return 100 * sum(p["engagement"] for p in posts if p["impressions"]) / seen if seen else 0.0


def analyse(folder: Path, today: date, settings: dict):
    summary, actions = [], []
    span = max(1, int(settings["period_days"]))
    platforms = by_platform(folder, today)
    for name, posts in sorted(platforms.items()):
        recent = [p for p in posts if p["age"] < span]
        before = [p for p in posts if span <= p["age"] < 2 * span]
        quiet = min(p["age"] for p in posts)
        summary.append(f"{name}: {len(recent)} post(s) in {span} days, engagement {rate(recent):.1f}%")
        if quiet > settings["quiet_days"]:
            actions.append(Action(60 + min(quiet, 25), f"Publish on {name}", f"Last post was {quiet} days ago."))
        floor = 1 - min(settings["drop_percent"], 100) / 100
        if len(recent) >= 2 and len(before) >= 2 and rate(before) > 0 and rate(recent) < floor * rate(before):
            actions.append(Action(80, f"Review the drop on {name}",
                                  f"Engagement fell from {rate(before):.1f}% to {rate(recent):.1f}% "
                                  f"between the last two {span}-day periods."))
        formats = defaultdict(list)
        for post in posts:
            if post["age"] < 90 and post["format"] and post["impressions"]:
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


def charts(folder: Path, today: date):
    platforms = by_platform(folder, today)
    recent = {k: [p for p in v if p["age"] < 90] for k, v in sorted(platforms.items())}
    return [("Engagement % by platform (90 days)", [(k, rate(v)) for k, v in recent.items()]),
            ("Posts by platform (90 days)", [(k, float(len(v))) for k, v in recent.items()])]


def write_demo(folder: Path, today: date) -> None:
    d = lambda n: core.days_ago(today, n)
    core.write_csv(folder / "posts.csv", TABLES[0].names, [
        [d(1), "linkedin", "Shipping notes", "text", 900, 18, 3, 1],
        [d(6), "linkedin", "Launch thread", "text", 1100, 20, 2, 1],
        [d(16), "linkedin", "Build in public", "carousel", 1500, 80, 14, 9],
        [d(22), "linkedin", "Lessons learned", "carousel", 1300, 66, 11, 6],
        [d(8), "youtube", "Demo walkthrough", "video", 600, 40, 5, 2],
        [d(19), "youtube", "Setup guide", "video", 700, 45, 8, 3],
    ])
