#!/usr/bin/env python3
"""Generate beginner tutorial topic ideas with the Grok API.

Part of the AI Creator Workflow Kit: turns a niche + audience into
tutorial topic rows you can paste into templates/tutorial-topic-board.csv.

Requires an xAI API key in the XAI_API_KEY environment variable.
Without a key, runs in dry-run mode and prints the prompt it would send,
so the workflow can be reviewed before spending any credits.

Usage:
    XAI_API_KEY=... python scripts/grok_topic_ideas.py \
        --niche "AI tools" --audience "new creators" --count 5
    python scripts/grok_topic_ideas.py --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request

API_URL = "https://api.x.ai/v1/chat/completions"
DEFAULT_MODEL = os.environ.get("GROK_MODEL", "grok-4")


def build_prompt(niche: str, audience: str, count: int) -> str:
    return (
        f"Give me {count} beginner-friendly tutorial topic ideas about {niche} "
        f"for {audience}. For each idea return one CSV row with columns: "
        "topic,audience,hook,tool,status,notes. "
        "Use status=draft. Hooks must be specific and honest: no income "
        "promises, no clickbait. Output only the CSV rows, no header."
    )


def call_grok(prompt: str, api_key: str, model: str) -> str:
    payload = json.dumps(
        {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "You help creators plan honest, useful tutorials.",
                },
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.7,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"].strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--niche", default="AI tools")
    parser.add_argument("--audience", default="new creators")
    parser.add_argument("--count", type=int, default=5)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the prompt instead of calling the API.",
    )
    args = parser.parse_args()

    prompt = build_prompt(args.niche, args.audience, args.count)
    api_key = os.environ.get("XAI_API_KEY", "")

    if args.dry_run or not api_key:
        if not api_key and not args.dry_run:
            print("XAI_API_KEY not set; showing dry-run prompt instead.\n", file=sys.stderr)
        print(prompt)
        return 0

    print(call_grok(prompt, api_key, args.model))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
