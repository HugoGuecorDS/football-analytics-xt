"""Plot a heatmap of p_goal per zone using matplotlib."""
import polars as pl
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from xt_model.grids import ZoneGrid

INP = Path("data/processed/zone_baseline.parquet")
FIG = Path("reports/figures/zone_pgoal_heatmap.png")

def main():
    grid = ZoneGrid()
    df = pl.read_parquet(INP)
    arr = np.zeros((grid.ny, grid.nx))
    for row in df.iter_rows(named=True):
        z = int(row["zone"])
        iy = z // grid.nx
        ix = z % grid.nx
        arr[iy, ix] = float(row["p_goal"])

    fig, ax = plt.subplots()
    im = ax.imshow(arr, origin="lower")
    ax.set_title("Baseline p(goal) by zone")
    plt.colorbar(im, ax=ax)
    FIG.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(FIG, dpi=200, bbox_inches="tight")
    print(f"Saved {FIG}")

if __name__ == "__main__":
    main()
