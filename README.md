# 🎧 Listening Memoir

RAG over my Spotify listening history, 2020–2026. Milestones 0 and 1 are done; the rest are mine to build.

## Setup (Mac/Linux)

```bash
cd listening-memoir
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
git init && git add . && git commit -m "Milestones 0-1: setup and data loading"
```

Copy your `Streaming_History_Audio_*.json` files into `data/raw/`. The `data/` folder is in `.gitignore`, so your listening history (and IP addresses) never reach GitHub.

## Milestone 0: Explore
```bash
jupyter notebook explore.ipynb
```
Run the cells top to bottom, then fill in "My notes" at the end.

## Milestone 1: Load
```bash
python step1_load.py
```
This creates `data/spotify.duckdb` with one table, `plays`:

| Column | Type | Notes |
|---|---|---|
| `played_at` | timestamp | Local time (America/New_York) |
| `ms_played` | int | Milliseconds played |
| `counted` | bool | True when it played 30s or more (a Spotify "stream") |
| `track`, `artist`, `album` | text | |
| `track_uri` | text | Unique song ID |
| `country` | text | Where you streamed from |
| `skipped` | bool | Nulls treated as false |

**✅ Checkpoint:** the date range covers 2020–2026, and the hours per year look believable next to the Spotify Wrapped totals you remember.

Quick look in Python:
```python
import duckdb
con = duckdb.connect("data/spotify.duckdb", read_only=True)
con.sql("SELECT artist, ROUND(SUM(ms_played)/3.6e6,1) AS hours FROM plays GROUP BY 1 ORDER BY 2 DESC LIMIT 10").show()
```

## Next: Milestone 2
Explore with SQL and write `evals/truth.md`. See the guided project doc.
