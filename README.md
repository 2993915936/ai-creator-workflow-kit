# AI Creator Workflow Kit

A small open-source workflow kit for creators who use AI tools for research,
tutorials, and weekly reviews. Built by a beginner creator, for beginner
creators: research first, publish useful tutorials, review the numbers,
improve the next post.

## What this project does

- Turns AI tool trends into beginner-friendly tutorial topics.
- Generates new topic ideas with the Grok API (xAI), ready to paste into the
  topic board.
- Tracks X post performance (impressions, likes, replies, saves, clicks)
  with a simple review sheet.
- Computes engagement stats and writes a weekly review you can act on.
- Checks free AI resources before recommending them: price, card
  requirement, region, limits, and risk.

## Quick start

No dependencies beyond Python 3.10+.

```bash
# 1. Generate this week's review from the CSV templates
python scripts/make_weekly_review.py

# 2. Preview the Grok topic-idea prompt (no API key needed)
python scripts/grok_topic_ideas.py --dry-run

# 3. Generate real topic ideas with Grok
XAI_API_KEY=your_key python scripts/grok_topic_ideas.py \
    --niche "AI tools" --audience "new creators" --count 5
```

## Files

| File | Purpose |
| --- | --- |
| `templates/tutorial-topic-board.csv` | Topic ideas: audience, hook, tool, status, notes |
| `templates/x-post-review.csv` | Post metrics and lessons learned |
| `templates/free-resource-checklist.md` | Checks for price, limits, region, and risk |
| `scripts/make_weekly_review.py` | Weekly review with engagement stats from the CSVs |
| `scripts/grok_topic_ideas.py` | Grok-powered tutorial topic generator (CSV output) |
| `weekly-review.md` | Latest generated review (example output) |

## Example output

Running the review script on the included templates produces:

```markdown
# Weekly Review

## Pipeline

- Tutorial topics tracked: 3
  - draft: 2
  - research: 1

## Post performance

- Posts tracked: 1
- Total impressions: 0
...
```

Fill in real metrics after posting; the script ranks your top posts by
engagement rate and collects the lessons you recorded.

## Workflow

1. **Research** — check a free resource with the checklist before trusting it.
2. **Plan** — add topics to the board, or generate ideas with Grok.
3. **Publish** — one useful tutorial at a time; no income promises.
4. **Review** — record metrics at 24h and 72h, run the weekly review,
   and let the numbers pick next week's topic.

## Roadmap

- [ ] Grok-powered hook rewriting for draft topics
- [ ] Import post metrics from X analytics export
- [ ] Notion template version of the topic board
- [ ] Chinese/English bilingual templates

## Why I built it

I am building AI-assisted workflows for content research, X operations,
affiliate marketing, and digital products, starting from zero followers.
This kit keeps the process honest and simple, and I use it for my own
weekly planning. Feedback and issues are welcome.

## License

MIT — see [LICENSE](LICENSE).
