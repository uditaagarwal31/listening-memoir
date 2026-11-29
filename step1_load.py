"""Milestone 1: Load all Spotify JSON files into one clean DuckDB table called `plays`.

Run: python step1_load.py
"""
import glob
import os

import duckdb

DATA_DIR = "data/raw"
DB_PATH = "data/spotify.duckdb"
LOCAL_TZ = "America/New_York"  # Spotify's timestamps are UTC; this converts them to your local time

files = sorted(glob.glob(os.path.join(DATA_DIR, "Streaming_History_Audio_*.json")))
if not files:
    raise SystemExit(f"No Streaming_History_Audio_*.json files found in {DATA_DIR}/")

con = duckdb.connect(DB_PATH)
file_list = "[" + ", ".join("'" + f.replace("'", "''") + "'" for f in files) + "]"

con.execute(f"""
CREATE OR REPLACE TABLE plays AS
SELECT
    timezone('{LOCAL_TZ}', CAST(ts AS TIMESTAMPTZ)) AS played_at,  -- local time
    ms_played,
    ms_played >= 30000                             AS counted,    -- Spotify counts a stream at 30s
    master_metadata_track_name                     AS track,
    master_metadata_album_artist_name              AS artist,
    master_metadata_album_album_name               AS album,
    spotify_track_uri                              AS track_uri,
    conn_country                                   AS country,
    COALESCE(skipped, FALSE)                       AS skipped
FROM read_json_auto({file_list}, union_by_name = true)
WHERE spotify_track_uri IS NOT NULL   -- music only: drops podcasts and audiobooks
""")

rows, first, last, hours, artists, streams = con.execute("""
    SELECT COUNT(*), MIN(played_at), MAX(played_at),
           ROUND(SUM(ms_played) / 3.6e6, 1), COUNT(DISTINCT artist),
           COUNT(*) FILTER (WHERE counted)
    FROM plays
""").fetchone()

print(f"Loaded {rows:,} music plays from {len(files)} files into {DB_PATH}")
print(f"  Streams (30s+):  {streams:,}")
print(f"  Date range:      {first:%b %d, %Y} to {last:%b %d, %Y}")
print(f"  Total listening: {hours:,} hours across {artists:,} artists")
print("\nHours by year:")
for year, yr_hours in con.execute("""
    SELECT year(played_at), ROUND(SUM(ms_played) / 3.6e6, 1)
    FROM plays GROUP BY 1 ORDER BY 1
""").fetchall():
    print(f"  {year}: {yr_hours:,}")

con.close()
