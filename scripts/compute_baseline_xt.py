"""Build a simple zone-based baseline: probability of a shot and of a goal by zone.

This is NOT a full xT yet, but a first baseline to visualize threat patterns.
"""
import polars as pl
import numpy as np
from pathlib import Path

from xt_model.grids import ZoneGrid

INP = Path("data/processed/events_xt.parquet")
OUT_ZONE = Path("data/processed/zone_baseline.parquet")

def main():
    grid = ZoneGrid(pitch_length=120, pitch_width=80, nx=12, ny=8)

    df = pl.read_parquet(INP)

    # Assign zones to start location (events without coordinates are dropped)
    df = df.drop_nulls(subset=["x","y"]).with_columns([
        pl.struct(["x","y"]).map_elements(
            lambda s: grid.coord_to_zone(s["x"], s["y"])
        ).alias("zone")
    ])

    shots = (df["event_type"] == "shot")
    goals = shots & (df["shot_outcome"].fill_null("").str.to_lowercase() == "goal")

    agg = pl.DataFrame({
        "zone": df["zone"],
        "is_shot": shots.cast(pl.Int8),
        "is_goal": goals.cast(pl.Int8),
    }).groupby("zone").agg([
        pl.len().alias("n_events"),
        pl.col("is_shot").mean().alias("p_shot"),
        pl.col("is_goal").mean().alias("p_goal"),
    ]).sort("zone")

    OUT_ZONE.parent.mkdir(parents=True, exist_ok=True)
    agg.write_parquet(OUT_ZONE)
    print(f"Wrote {OUT_ZONE} with {agg.height} rows")

if __name__ == "__main__":
    main()
