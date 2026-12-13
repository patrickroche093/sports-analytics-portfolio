"""Build data/processed/fourth_down_pbp_trimmed.csv.gz from the full play-by-play file.

The full file (2022-2025 nflverse play-by-play, 155,579 plays x 48 columns, about 43 MB) is too
large to upload to GitHub, so this keeps every play but only the 21 columns the notebook uses.
No rows are dropped or changed.

Usage (from the analysis/ folder, with the full file saved as ../data/raw/fourth_down_pbp_2022_2025.xlsx):
    python trim_raw_data.py
"""
from pathlib import Path
import pandas as pd

RAW = Path("../data/raw/fourth_down_pbp_2022_2025.xlsx")
OUT = Path("../data/processed/fourth_down_pbp_trimmed.csv.gz")

COLUMNS = [
    "game_id", "play_id", "season", "week", "posteam", "defteam", "qtr",
    "quarter_seconds_remaining", "game_seconds_remaining", "down", "ydstogo",
    "yardline_100", "score_differential", "play_type", "fourth_down_converted",
    "field_goal_attempt", "field_goal_result", "kick_distance", "punt_attempt",
    "return_touchdown", "wp",
]

df = pd.read_excel(RAW, header=5)  # first 5 lines of the file are source notes
OUT.parent.mkdir(parents=True, exist_ok=True)
df[COLUMNS].to_csv(OUT, index=False, compression={"method": "gzip", "mtime": 0})
print(f"{len(df):,} plays x {len(COLUMNS)} columns -> {OUT} ({OUT.stat().st_size / 1e6:.1f} MB)")
