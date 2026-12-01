from typing import NamedTuple


class Position(NamedTuple):
    x: int
    y: int
    z: int

    def __add__(self, other: object) -> Position:
        if not isinstance(other, Position):
            return NotImplemented

        return Position(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: object) -> Position:
        if not isinstance(other, Position):
            return NotImplemented

        return Position(self.x - other.x, self.y - other.y, self.z - other.z)

    def __abs__(self) -> int:
        return abs(self.x) + abs(self.y) + abs(self.z)

    def __mul__(self, other: object) -> Position:
        if not isinstance(other, int):
            return NotImplemented

        return Position(self.x * other, self.y * other, self.z * other)
