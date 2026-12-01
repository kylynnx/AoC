from collections import defaultdict

from named_point import NamedPoint, Point


class Grid:
    def __init__(self, min_x: int, max_x: int, min_y: int, max_y: int, seeds: list[NamedPoint], unbounded: set[str]) -> None:
        self.min_x = min_x
        self.max_x = max_x
        self.min_y = min_y
        self.max_y = max_y
        self.seeds = {_.name: _ for _ in seeds}
        self._grid = defaultdict(str)
        self.areas = {point.name: {point.coordinates} for point in seeds}
        self.unbounded = unbounded
        self.growing_seeds = {_.name for _ in seeds}
        self._previous_updates = {_.name: [_] for _ in seeds}

        for point in seeds:
            self._grid[point.coordinates] = point.name

    def __contains__(self, item: Point) -> bool:
        return self.min_x <= item.x <= self.max_x and self.min_y <= item.y <= self.max_y

    @property
    def max_area(self) -> int:
        return max(len(_) for n, _ in self.areas.items() if n not in self.unbounded)

    def flood_fill(self) -> None:
        while self.growing_seeds  and any(_ not in self.unbounded for _ in self.growing_seeds):
            claims = defaultdict(set)
            grows = set()
            updates = defaultdict(list)

            for point in self.growing_seeds:
                for growing_point in self._previous_updates[point]:
                    for neighbor in growing_point.neighbors():
                        if neighbor.coordinates in self.areas[point] or self._grid[neighbor.coordinates] != "":
                            continue

                        claims[neighbor.coordinates].add(point)

            for coordinate, claimers in claims.items():
                if len(claimers) == 1:
                    claimer = list(claimers)[0]
                    self._grid[coordinate] = claimer.lower()
                    updates[claimer].append(Point(*coordinate))
                    grows.add(claimer)
                    self.areas[claimer].add(coordinate)
                else:
                    self._grid[coordinate] = "."

            self.growing_seeds = grows
            self._previous_updates = updates
