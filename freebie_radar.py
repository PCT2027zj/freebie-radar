#!/usr/bin/env python3
"""Freebie Radar: find and grade free API credits, trials and licenses.

Uses the Epochal Search API (set EPOCHAL_API_KEY) to scan the web for
newly announced free tiers, then grades each find S/A/B and writes a
Markdown report. Without a key it prints the planned queries (dry run).
"""
import argparse, json, os, sys, urllib.request

QUERIES = [
    "free API credits no credit card announcement",
    "free tier API tokens developers launch",
    "open source credits program API free",
    "免费 API 额度 免绑卡 开发者",
]

def search(query, api_key, limit=5):
    req = urllib.request.Request(
        "https://api.epochal.com/v1/search",
        data=json.dumps({"query": query, "limit": limit}).encode(),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def grade(text):
    t = text.lower()
    if any(k in t for k in ("no credit card", "免绑卡", "$1000", "$400", "100m tokens")):
        return "S"
    if any(k in t for k in ("free tier", "free credits", "免费额度")):
        return "A"
    return "B"

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--limit", type=int, default=5)
    p.add_argument("--out", default="report.md")
    a = p.parse_args(argv)
    key = os.environ.get("EPOCHAL_API_KEY")
    if not key:
        print("Dry run (no EPOCHAL_API_KEY). Planned queries:")
        for q in QUERIES:
            print(" -", q)
        return 0
    rows = []
    for q in QUERIES:
        try:
            data = search(q, key, a.limit)
        except Exception as e:
            print(f"query failed: {q}: {e}", file=sys.stderr)
            continue
        for item in data.get("results", []):
            title = item.get("title", "")
            rows.append((grade(title + " " + item.get("snippet", "")), title, item.get("url", "")))
    rows.sort()
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("# Freebie Radar report\n\n")
        for g, title, url in rows:
            f.write(f"- **{g}** [{title}]({url})\n")
    print(f"Wrote {len(rows)} finds to {a.out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
