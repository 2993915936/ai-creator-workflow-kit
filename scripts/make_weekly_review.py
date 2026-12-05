from pathlib import Path
import csv

root = Path(__file__).resolve().parents[1]
topics = root / "templates" / "tutorial-topic-board.csv"
posts = root / "templates" / "x-post-review.csv"
out = root / "weekly-review.md"

def count_rows(path):
    with path.open(newline="", encoding="utf-8") as f:
        return max(0, sum(1 for _ in csv.DictReader(f)))

out.write_text(
    "# Weekly Review\n\n"
    f"- Tutorial topics tracked: {count_rows(topics)}\n"
    f"- X posts tracked: {count_rows(posts)}\n\n"
    "## Next actions\n\n"
    "- Pick one tutorial topic.\n"
    "- Publish one useful post.\n"
    "- Review saves, replies, and clicks.\n",
    encoding="utf-8",
)
print(f"Wrote {out}")
