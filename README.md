# Freebie Radar

A small open-source CLI that scans the web for newly announced free API
credits, free tiers, trials and open-source credit programs, grades each
find (S/A/B), and writes a Markdown report.

It is built for indie developers who want to catch legitimate free quotas
before they expire, without wading through fake "free money" posts:
finds that require a credit card, payment, or real-name verification are
meant to be flagged, not auto-claimed.

## Usage

```bash
export EPOCHAL_API_KEY=your_key   # Epochal Search API
python3 freebie_radar.py --limit 5 --out report.md
```

Without a key it runs in dry-run mode and prints the planned queries.

## Roadmap

- More sources and languages (EN/ZH/JA)
- Expiry tracking and a claimed-credits ledger
- Official-page verification before grading

## License

MIT
