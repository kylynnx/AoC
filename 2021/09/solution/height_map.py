from collections import defaultdict


class HeightMap:
    def __init__(self, heightmap: str) -> None:
        with open(heightmap) as f:
            lines = [_.strip() for _ in f.readlines()]

        self._dim_y = len(lines)
        self._dim_x = len(lines[0])
        self._height_map = {}

        for y, line in enumerate(lines):
            for x, height in enumerate(line):
                self._height_map[x + 1j * y] = int(height)

        self._risk_level = None
        self._low_points = None
        self._neighbor_map = None
        self._basins = None

    def __contains__(self, item: complex) -> bool:
        return item in self._height_map

    @property
    def basins(self) -> list[set[complex]]:
        if self._basins is None:
            self._basins = self._determine_basins()

        return self._basins

    @property
    def low_points(self) -> list[complex]:
        if self._low_points is None:
            self._low_points = self._determine_low_points()

        return self._low_points

    @property
    def neighbor_map(self) -> dict[complex, set[complex]]:
        if self._neighbor_map is None:
            self._neighbor_map = self._build_neighbor_map()

        return self._neighbor_map

    @property
    def risk_level(self) -> int:
        if self._risk_level is None:
            self._risk_level = sum(self._height_map[_] + 1 for _ in self.low_points)

        return self._risk_level

    def _build_neighbor_map(self) -> dict[complex, set[complex]]:
        neighbor_map = defaultdict(set)
        directions = [1, -1, 1j, -1j]

        for x in range(0, self._dim_x):
            for y in range(0, self._dim_y):
                position = x + y * 1j
                for direction in directions:
                    neighbor = position + direction

                    if neighbor in self._height_map:
                        neighbor_map[position].add(neighbor)

        return neighbor_map

    def _determine_basins(self) -> list[set[complex]]:
        basins = []

        for low_point in self.low_points:
            basin = {low_point}
            queue = [low_point]

            while queue:
                position = queue.pop()
                for neighbor in self.neighbor_map[position]:
                    if neighbor not in basin and self._height_map[neighbor] < 9:
                        basin.add(neighbor)
                        queue.append(neighbor)
            basins.append(basin)

        return basins

    def _determine_low_points(self) -> list[complex]:
        low_points = []

        for point in self._height_map:
            depth = self._height_map[point]

            if any(self._height_map[neighbor] <= depth for neighbor in self.neighbor_map[point]):
                continue

            low_points.append(point)

        return low_points
