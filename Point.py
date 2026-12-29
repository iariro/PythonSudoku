from __future__ import annotations

class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __str__(self):
        return f'({self.x},{self.y})'

    def Equals(self, point: Point) -> bool:
        return self.x == point.x and self.y == point.y
