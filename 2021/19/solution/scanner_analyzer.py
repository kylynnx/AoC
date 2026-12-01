from itertools import permutations

from linear_algebra import Coordinate, Isometry, Transformation, isometries_builder
from scanner import Scanner


type Distance = float | int
type CoordinatePair = tuple[Coordinate, Coordinate]


class ScannerAnalyzer:
    def __init__(self, isometries: list[Isometry] | None = None, required_matches: int = 12) -> None:
        self._isometries = isometries_builder() if isometries is None else isometries
        self._required_matches = required_matches
        self._required_distances = (required_matches * (required_matches - 1)) // 2 - 1

    def analyze_scanners(self, source: Scanner, target: Scanner) -> Transformation | None:
        shared_distances = self._get_shared_distances(source=source, target=target)

        if shared_distances is None:
            return None

        coordinates = self._find_coordinate_pairs(source=source, target=target, shared_distances=shared_distances)

        return self._find_transformation(coordinates=coordinates)

    def _get_shared_distances(self, source: Scanner, target: Scanner) -> set[Distance] | None:
        shared_distances = set(source.distances.keys()).intersection(set(target.distances.keys()))

        if len(shared_distances) >= self._required_distances:
            return shared_distances

        return None

    @staticmethod
    def _find_coordinate_pairs(source: Scanner, target: Scanner, shared_distances: set[Distance]) -> set[CoordinatePair]:
        coordinates = set()
        for d, m in permutations(shared_distances, 2):
            shared_source = set(source.distances[d]).intersection(source.distances[m])
            shared_target = set(target.distances[d]).intersection(target.distances[m])
            if shared_source and shared_target:
                coordinates.add((shared_source.pop(), shared_target.pop()))

        return coordinates

    def _find_transformation(self, coordinates: set[CoordinatePair]) -> Transformation | None:
        for candidate in self._isometries:
            origins = set(target - candidate.apply(source) for source, target in coordinates)
            if len(origins) == 1:
                return Transformation(isometry=candidate, offset=origins.pop())

        return None
