# HealthScan

Minimal, AI-summarized food scanner. Python + Flet.

Neutral 1-line summaries of each ingredient + any company recalls / scandals,
all generated on-demand from free data sources and cached in a local SQLite DB.

## Cost: $0 for the MVP

| Service | Purpose | Free tier |
|---|---|---|
| Google Gemini 2.0 Flash | All AI summaries | ~15 req/min, 1M tokens/day |
| OpenFoodFacts | Product + ingredient data | Unlimited, no key |
| openFDA recalls | Recall history | Unlimited, no key |
| NewsAPI (optional) | Company news | 100 req/day |

Caching means each unique ingredient or brand costs at most one Gemini call,
ever — so after a few scans you're effectively free forever.

## Setup

1. Install Python 3.10+.
2. Create & activate a virtualenv:
   ```
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   ```
3. Install deps:
   ```
   pip install -r requirements.txt
   ```
4. Get a **free Gemini API key**: https://aistudio.google.com/apikey
5. Configure env:
   ```
   cp .env.example .env
   # edit .env and paste your GEMINI_API_KEY
   ```
6. Run:
   ```
   python main.py
   ```

The app runs as a desktop window today. Packaging to Android/iOS is one command
once the MVP feels good (see "Packaging" below).

## Using it

- Type a product name (e.g. `Oreo`, `Cheerios`) or a barcode (8–13 digits, e.g.
  `3017620422003`) and hit Search.
- You'll see an overall 1-line summary, each ingredient with a color dot
  (green / yellow / gray), and any recent company news or FDA recalls.
- Tap any ingredient row for a deeper AI explanation.

## Packaging to Android later

Flet bundles Flutter under the hood, so:
```
flet build apk
```
You'll need the Flutter SDK installed. Do this after the desktop MVP is solid.
Publishing to Google Play costs a one-time $25 developer fee.

## Architecture

```
main.py               Flet UI (single file, 3 screens)
app/
  config.py           Env loading
  cache.py            SQLite cache (TTL-based)
  ai.py               Gemini wrapper, graceful if key missing
  sources.py          OpenFoodFacts + openFDA + NewsAPI
  summarizer.py       Batches AI calls, caches everything
```

## Privacy

No accounts, no telemetry. All searches and cache stay on your machine in
`cache.db`. The only outbound traffic is to the APIs listed above.
