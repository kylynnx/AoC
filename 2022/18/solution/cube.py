from typing import NamedTuple


class Point(NamedTuple):
    x: int
    y: int
    z: int


class Cube:
    def __init__(self, center: Point) -> None:
        self._center = center
        self._neighbors = None

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Cube):
            return NotImplemented

        return self._center == value.center

    def __hash__(self) -> int:
        return hash(self._center)

    def __le__(self, other) -> bool:
        if not isinstance(other, Cube):
            return NotImplemented

        return self._center.x <= other.center.x and self._center.y <= other.center.y and self._center.z <= other.center.z

    @property
    def center(self) -> Point:
        return self._center

    @property
    def neighbors(self) -> list[Cube]:
        if self._neighbors is None:
            self._neighbors = [
                Cube(Point(self._center.x + 1, self._center.y, self._center.z)),
                Cube(Point(self._center.x - 1, self._center.y, self._center.z)),

                Cube(Point(self._center.x, self._center.y + 1, self._center.z)),
                Cube(Point(self._center.x, self._center.y - 1, self._center.z)),

                Cube(Point(self._center.x, self._center.y, self._center.z + 1)),
                Cube(Point(self._center.x, self._center.y, self._center.z - 1)),
            ]

        return self._neighbors
