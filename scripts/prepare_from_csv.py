"""Ingest a generic events CSV (passes + shots) and produce a tidy Parquet for xT.

Expected columns (at minimum):
match_id, team, player, minute, second, event_type, outcome, x, y, end_x, end_y, shot_outcome
Coordinates must be StatsBomb-like: length=120, width=80.
"""
import polars as pl
from pathlib import Path

RAW_CSV = Path("data/raw/events.csv")          # <-- Put your CSV here
OUT_PARQUET = Path("data/processed/events_xt.parquet")

REQUIRED = ["match_id","team","player","minute","second","event_type","x","y"]

def main():
    df = pl.read_csv(RAW_CSV, ignore_errors=True)

    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Normalize types and basic cleaning
    df = df.with_columns([
        pl.col("minute").cast(pl.Int64, strict=False),
        pl.col("second").cast(pl.Int64, strict=False),
        pl.col("x").cast(pl.Float64, strict=False),
        pl.col("y").cast(pl.Float64, strict=False),
        pl.col("end_x").cast(pl.Float64, strict=False),
        pl.col("end_y").cast(pl.Float64, strict=False),
        pl.col("event_type").str.to_lowercase(),
    ])

    # Keep only passes and shots
    df = df.filter(pl.col("event_type").is_in(["pass","shot"]))

    # Minimal schema for xT
    out = df.select([
        "match_id","team","player","minute","second","event_type",
        "x","y","end_x","end_y","outcome","shot_outcome"
    ])

    OUT_PARQUET.parent.mkdir(parents=True, exist_ok=True)
    out.write_parquet(OUT_PARQUET)
    print(f"Written: {OUT_PARQUET} ({out.height} rows)")

if __name__ == "__main__":
    main()
