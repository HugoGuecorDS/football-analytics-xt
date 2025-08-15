from dataclasses import dataclass
from typing import Tuple

@dataclass
class ZoneGrid:
    """Rectangular pitch grid used by xT.
    Coordinates assume a 120x80 pitch (StatsBomb-like), origin at (0,0) bottom-left.
    """
    pitch_length: int = 120
    pitch_width: int = 80
    nx: int = 12
    ny: int = 8

    def zone_index(self, ix: int, iy: int) -> int:
        return iy * self.nx + ix

    def coord_to_zone(self, x: float, y: float) -> int:
        """Map (x,y) to zone index [0, nx*ny). Clamps coordinates to pitch bounds."""
        x = min(max(x, 0.0), self.pitch_length - 1e-9)
        y = min(max(y, 0.0), self.pitch_width - 1e-9)
        ix = int(x / (self.pitch_length / self.nx))
        iy = int(y / (self.pitch_width / self.ny))
        return self.zone_index(ix, iy)

    def zone_bounds(self, zone: int) -> Tuple[float, float, float, float]:
        """Return (x0, x1, y0, y1) bounds for a zone index."""
        ix = zone % self.nx
        iy = zone // self.nx
        x0 = ix * (self.pitch_length / self.nx)
        x1 = (ix + 1) * (self.pitch_length / self.nx)
        y0 = iy * (self.pitch_width / self.ny)
        y1 = (iy + 1) * (self.pitch_width / self.ny)
        return x0, x1, y0, y1
