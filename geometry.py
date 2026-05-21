from dataclasses import dataclass
import math


@dataclass
class Point:
    x: float = 0.0
    y: float = 0.0

    def distance(self, other: 'Point') -> float:
        return math.hypot(self.x - other.x, self.y - other.y)
    
    # implementation de +
    def __add__(self, other):
        match other:
            case Point():
                return Point(self.x + other.x, self.y + other.y)
            case (x2, y2):
                return Point(self.x + x2, self.y + y2)
            case [x2, y2]:
                return Point(self.x + x2, self.y + y2)
            case float() | int():
                return Point(self.x + other, self.y + other)
            case _:
                return NotImplemented
            
    # implementation de + sur le membre de droite (right)
    def __radd__(self, other):
        return self + other
    
    # NB: add in place => __iadd__