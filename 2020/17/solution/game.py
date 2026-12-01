from collections import defaultdict
from enum import Enum

from neighbor_factory import NeighborFactory
from point import Point


class CellState(Enum):
    ACTIVE = "#"
    INACTIVE = "."


class Game:
    def __init__(self, initial_state_file: str, dimension: int, neighbors_to_stay_active: set[int],
                 neighbors_to_become_active: set[int]) -> None:
        self._dimension = dimension
        self._neighbors_to_stay_active = neighbors_to_stay_active
        self._neighbors_to_become_active = neighbors_to_become_active
        self._active_positions: list[Point] = []
        self._load_initial_state(initial_state_file)
        self._neighbor_factory = NeighborFactory(dimension=dimension)

    @property
    def active_units(self) -> int:
        return len(self._active_positions)

    def _load_initial_state(self, filename: str) -> None:
        with open(filename) as f:
            lines = [_.strip() for _ in f.readlines()]

        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                state = CellState(c)

                if state is CellState.ACTIVE:
                    coordinates = (x, y) + (0,) * (self._dimension - 2)
                    self._active_positions.append(Point(coordinates=coordinates))

    def run(self, rounds: int) -> None:
        simulated_rounds = 0

        while simulated_rounds < rounds:
            self._step()
            simulated_rounds += 1

    def _step(self) -> None:
        active_neighbors_count = defaultdict(int)

        for position in self._active_positions:
            for neighbor in self._neighbor_factory.get(point=position):
                active_neighbors_count[neighbor] += 1

        new_active_positions = []
        for position, active_neighbor_count in active_neighbors_count.items():
            if (
                (position in self._active_positions and active_neighbor_count in self._neighbors_to_stay_active) or
                (position not in self._active_positions and active_neighbor_count in self._neighbors_to_become_active)
            ):
                new_active_positions.append(position)
        self._active_positions = new_active_positions
