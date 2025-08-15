"""Process StatsBomb Open Data JSON (events) into a tidy Parquet for xT.
Assumes event JSON files under data/raw/events/*.json as per the open-data repo.
"""
import json
from pathlib import Path
import polars as pl

RAW = Path("data/raw")
OUT = Path("data/processed/events_xt.parquet")

def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def sb_event_rows(events_json, match_id):
    rows = []
    for ev in events_json:
        et = ev.get("type", {}).get("name")
        if et not in ("Pass","Shot"):
            continue
        loc = ev.get("location") or [None, None]
        x, y = (float(loc[0]) if loc and len(loc) > 0 else None,
                float(loc[1]) if loc and len(loc) > 1 else None)

        end_x = end_y = None
        if et == "Pass":
            end_loc = (ev.get("pass") or {}).get("end_location") or [None, None]
            end_x = float(end_loc[0]) if end_loc and len(end_loc) > 0 else None
            end_y = float(end_loc[1]) if end_loc and len(end_loc) > 1 else None

        shot_outcome = None
        if et == "Shot":
            so = (ev.get("shot") or {}).get("outcome", {}).get("name")
            shot_outcome = so

        outcome = None
        if et == "Pass":
            outcome = (ev.get("pass") or {}).get("outcome", {}).get("name")

        rows.append({
            "match_id": match_id,
            "team": ev.get("team", {}).get("name"),
            "player": ev.get("player", {}).get("name"),
            "minute": ev.get("minute"),
            "second": ev.get("second"),
            "event_type": et.lower(),
            "x": x, "y": y, "end_x": end_x, "end_y": end_y,
            "outcome": outcome,
            "shot_outcome": shot_outcome,
        })
    return rows

def main():
    events_dir = RAW / "events"
    if not events_dir.exists():
        raise SystemExit("Expected data/raw/events/*.json. Please place StatsBomb event JSONs first.")

    all_rows = []
    for ev_path in events_dir.glob("*.json"):
        match_id = ev_path.stem
        try:
            evs = load_json(ev_path)
        except Exception as e:
            print(f"Skipping {ev_path}: {e}")
            continue
        all_rows.extend(sb_event_rows(evs, match_id))

    if not all_rows:
        raise SystemExit("No events were parsed. Check your JSON files.")

    df = pl.DataFrame(all_rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(OUT)
    print(f"Wrote {OUT} with {df.height} rows")

if __name__ == "__main__":
    main()
