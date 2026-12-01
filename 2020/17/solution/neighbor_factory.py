from itertools import product

from point import Point


class NeighborFactory:
    def __init__(self, dimension: int) -> None:
        self._dimension = dimension
        self._known_neighbors = {}
        self._units = [Point(_) for _ in product(range(-1, 2), repeat=self._dimension) if any(c != 0 for c in _)]

    def get(self, point: Point) -> list[Point]:
        if point.coordinates not in self._known_neighbors:
            self._known_neighbors[point.coordinates] = [point + _ for _ in self._units]

        return self._known_neighbors[point.coordinates]
