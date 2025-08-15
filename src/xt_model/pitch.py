from dataclasses import dataclass

@dataclass
class Pitch:
    """Simple container for pitch dimensions (StatsBomb-like units)."""
    length: int = 120
    width: int = 80
