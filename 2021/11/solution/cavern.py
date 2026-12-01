from collections import defaultdict
from collections.abc import Iterable

from dumbo_octopus import DumboOctopus


class Cavern:
    def __init__(self, filename: str) -> None:
        with open(filename) as f:
            lines = [_.strip() for _ in f]

        self._dimension_y = len(lines)
        self._dimension_x = len(lines[0])
        self._octopi: dict[complex, DumboOctopus] = {}
        self._neighbors = defaultdict(set)

        directions = [
            1,        # right
            -1,       # left
            1j,       # down
            -1j,      # up
            1 + 1j,   # right down
            1 - 1j,   # right up
            -1 + 1j,  # left down
            -1 - 1j,  # left up
        ]

        for y, line in enumerate(lines):
            for x, energy_level in enumerate(line):
                position = x + y * 1j
                self._octopi[position] = DumboOctopus(int(energy_level))

                for direction in directions:
                    neighbor = position + direction

                    if 0 <= neighbor.real < self._dimension_x and 0 <= neighbor.imag < self._dimension_y:
                        self._neighbors[neighbor].add(position)

    @property
    def flashes(self) -> int:
        return sum(octopus.flashes for octopus in self._octopi.values())

    @property
    def energy_level(self) -> int:
        return sum(octopus.energy_level for octopus in self._octopi.values())

    def simulate(self, steps: int) -> None:
        for _ in range(steps):
            self._simulate_step()

    def _simulate_step(self) -> None:
        flashing_octopi = self._induce_positions(self._octopi.keys())
        has_flashed = set()

        while flashing_octopi:
            has_flashed.update(flashing_octopi)
            new_flashing_octopi = set()

            for position in flashing_octopi:
                self._octopi[position].flash()

                new_flashing_octopi.update(self._induce_positions(self._neighbors[position]))

            flashing_octopi = new_flashing_octopi - has_flashed

        for octopus in self._octopi.values():
            octopus.reset()

    def _induce_positions(self, positions: Iterable[complex]) -> set[complex]:
        flashing_octopi = set()

        for position in positions:
            if self._octopi[position].induce() > 9:
                flashing_octopi.add(position)

        return flashing_octopi
