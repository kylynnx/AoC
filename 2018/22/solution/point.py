from typing import NamedTuple


class Point(NamedTuple):
    x: int
    y: int

    def __add__(self, other: object) -> Point:
        if not isinstance(other, Point):
            return NotImplemented

        return Point(self.x + other.x, self.y + other.y)

    def __mul__(self, other: object) -> Point:
        if not isinstance(other, int):
            return NotImplemented

        return Point(self.x * other, self.y * other)
