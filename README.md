# AI Creator Workflow Kit

A small open-source workflow kit for creators who use AI tools for research, tutorials, and weekly reviews.

## What this project does

- Turns AI tool trends into beginner-friendly tutorial topics.
- Tracks X post performance with a simple review sheet.
- Checks free AI resources before recommending them.
- Keeps a weekly review loop for content, clicks, and product ideas.

## Files

- `templates/tutorial-topic-board.csv` — topic ideas, audience, hook, and status.
- `templates/x-post-review.csv` — post metrics and lessons learned.
- `templates/free-resource-checklist.md` — checks for price, limits, region, and risk.
- `scripts/make_weekly_review.py` — creates a weekly review markdown file from the CSV templates.

## Quick start

```bash
python scripts/make_weekly_review.py
```

The script creates `weekly-review.md` with a simple summary you can edit before posting or planning the next week.

## Why I built it

I am building AI-assisted workflows for content research, X operations, affiliate marketing, and digital products. This kit keeps the process simple: research first, publish useful tutorials, review the numbers, and improve the next post.

## License

MIT
