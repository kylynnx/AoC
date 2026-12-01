from enum import Enum


class HexCoordinate:
    def __init__(self, q: int, r: int, s: int) -> None:
        self.q = q
        self.r = r
        self.s = s

    def __add__(self, other: HexCoordinate) -> HexCoordinate:
        return HexCoordinate(self.q + other.q, self.r + other.r, self.s + other.s)

    def __sub__(self, other: HexCoordinate) -> HexCoordinate:
        return HexCoordinate(self.q - other.q, self.r - other.r, self.s - other.s)

    @property
    def coordinates(self) -> tuple[int, int, int]:
        return self.q, self.r, self.s

    @property
    def neighbours(self) -> list[tuple[int, int, int]]:
        return [(self + _.value).coordinates for _ in Direction]


class Direction(Enum):
    e = HexCoordinate(q=1, r=0, s=-1)
    w = HexCoordinate(q=-1, r=0, s=1)
    nw = HexCoordinate(q=0, r=-1, s=1)
    ne = HexCoordinate(q=1, r=-1, s=0)
    sw = HexCoordinate(q=-1, r=1, s=0)
    se = HexCoordinate(q=0, r=1, s=-1)
