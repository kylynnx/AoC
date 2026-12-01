from typing import NamedTuple


class Point(NamedTuple):
    x: int
    y: int

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented

        if self.y == other.y:
            return self.x < other.x

        return self.y < other.y

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented

        if self.y == other.y:
            return self.x > other.x

        return self.y > other.y

    @property
    def neighbors(self) -> list[Point]:
        return [
            Point(x=self.x, y=self.y - 1),
            Point(x=self.x - 1, y=self.y),
            Point(x=self.x + 1, y=self.y),
            Point(x=self.x, y=self.y + 1),
        ]
