"""Export zone bounds to CSV for debugging/visualization."""
import csv
from pathlib import Path
from xt_model.grids import ZoneGrid

OUT = Path("data/processed/zone_bounds.csv")

def main():
    grid = ZoneGrid()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["zone","x0","x1","y0","y1"])
        for z in range(grid.nx * grid.ny):
            x0, x1, y0, y1 = grid.zone_bounds(z)
            w.writerow([z, x0, x1, y0, y1])
    print(f"Wrote {OUT}")

if __name__ == "__main__":
    main()
