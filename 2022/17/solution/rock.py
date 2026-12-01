from typing import NamedTuple


class Coordinate(NamedTuple):
    x: int
    y: int


type Rock = list[Coordinate]


class RockIterator:
    def __init__(self, rocks: list[Rock] | None = None) -> None:
        rocks = rocks or [
            [(0, 0), (1, 0), (2, 0), (3, 0)],  # -
            [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],  # +
            [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],  # inverse L
            [(0, 0), (0, 1), (0, 2), (0, 3)],  # |
            [(0, 0), (1, 0), (0, 1), (1, 1)]  # box
        ]
        self._current_index = 0
        self._rocks = [[Coordinate(*_) for _ in rock] for rock in rocks]
        self._rock_count = len(self._rocks)

    @property
    def index(self) -> int:
        return self._current_index

    def __next__(self) -> Rock:
        rock  = self._rocks[self._current_index]
        self._current_index = (self._current_index + 1) % self._rock_count

        return rock

    def reset(self) -> None:
        self._current_index = 0
