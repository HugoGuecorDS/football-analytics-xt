"""Plotting helpers for zone-based visuals."""
import numpy as np
import matplotlib.pyplot as plt
from .grids import ZoneGrid

def plot_zone_values(grid: ZoneGrid, values, title: str = "Zone values"):
    """Plot a heatmap of zone values (length nx*ny array)."""
    arr = np.array(values).reshape(grid.ny, grid.nx)  # rows = y, cols = x
    fig, ax = plt.subplots()
    im = ax.imshow(arr, origin="lower")
    ax.set_title(title)
    plt.colorbar(im, ax=ax)
    return fig, ax
