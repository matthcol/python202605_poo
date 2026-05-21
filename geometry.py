from dataclasses import dataclass
import math


@dataclass
class Point:
    x: float = 0.0
    y: float = 0.0

    def distance(self, other: 'Point') -> float:
        return math.hypot(self.x - other.x, self.y - other.y)