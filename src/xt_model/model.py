"""Minimal baseline model for xT differences between zones.

This is a placeholder that uses a static lookup table or defaults to zero.
You will replace it with a learned model later.
"""
from dataclasses import dataclass
from typing import Dict, Optional, List
import numpy as np
from .grids import ZoneGrid

@dataclass
class XTBaseline:
    grid: ZoneGrid
    zone_scores: Optional[Dict[int, float]] = None

    def __post_init__(self):
        # If no zone scores provided, initialize with zeros
        if self.zone_scores is None:
            self.zone_scores = {z: 0.0 for z in range(self.grid.nx * self.grid.ny)}

    def set_zone_scores(self, scores: Dict[int, float]):
        self.zone_scores = scores

    def delta_xt(self, start_zone: int, end_zone: int) -> float:
        """Return xT(end) - xT(start)."""
        return float(self.zone_scores.get(end_zone, 0.0) - self.zone_scores.get(start_zone, 0.0))
