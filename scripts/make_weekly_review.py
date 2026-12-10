#!/usr/bin/env python3
"""Generate a weekly creator review from the CSV templates.

Reads templates/tutorial-topic-board.csv and templates/x-post-review.csv,
computes simple engagement stats, and writes weekly-review.md.

Usage:
    python scripts/make_weekly_review.py [--out PATH]
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOPICS_CSV = ROOT / "templates" / "tutorial-topic-board.csv"
POSTS_CSV = ROOT / "templates" / "x-post-review.csv"


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def as_int(value: str | None) -> int:
    try:
        return int(float(value or 0))
    except ValueError:
        return 0


def engagement_rate(post: dict) -> float:
    impressions = as_int(post.get("impressions"))
    if impressions <= 0:
        return 0.0
    engaged = sum(as_int(post.get(k)) for k in ("likes", "replies", "saves", "clicks"))
    return engaged / impressions * 100


def build_review(topics: list[dict], posts: list[dict]) -> str:
    status_counts = Counter((t.get("status") or "unknown").strip() for t in topics)
    total_impressions = sum(as_int(p.get("impressions")) for p in posts)
    total_saves = sum(as_int(p.get("saves")) for p in posts)
    total_clicks = sum(as_int(p.get("clicks")) for p in posts)

    lines = [
        "# Weekly Review",
        "",
        "## Pipeline",
        "",
        f"- Tutorial topics tracked: {len(topics)}",
    ]
    for status, count in sorted(status_counts.items()):
        lines.append(f"  - {status}: {count}")
    lines += [
        "",
        "## Post performance",
        "",
        f"- Posts tracked: {len(posts)}",
        f"- Total impressions: {total_impressions}",
        f"- Total saves: {total_saves}",
        f"- Total clicks: {total_clicks}",
        "",
    ]

    ranked = sorted(posts, key=engagement_rate, reverse=True)
    if ranked and as_int(ranked[0].get("impressions")) > 0:
        lines += ["### Top posts by engagement rate", ""]
        for post in ranked[:5]:
            lines.append(
                f"- {post.get('date', '?')} · {post.get('post_topic', '(untitled)')} · "
                f"{as_int(post.get('impressions'))} impressions · "
                f"{engagement_rate(post):.2f}% engagement"
            )
        lines.append("")

    lessons = [p["lesson"].strip() for p in posts if (p.get("lesson") or "").strip()]
    if lessons:
        lines += ["## Lessons", ""]
        lines += [f"- {lesson}" for lesson in lessons]
        lines.append("")

    lines += [
        "## Next actions",
        "",
        "- Pick one tutorial topic from the board and move it to draft.",
        "- Publish one useful post; record its metrics after 24h and 72h.",
        "- Review saves, replies, and clicks before planning next week.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "weekly-review.md")
    args = parser.parse_args()

    review = build_review(read_rows(TOPICS_CSV), read_rows(POSTS_CSV))
    args.out.write_text(review, encoding="utf-8")
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
