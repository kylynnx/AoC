from itertools import combinations

from linear_algebra import Coordinate


class Scanner:
    def __init__(self, uid: int, beacons: list[Coordinate]) -> None:
        self._uid = uid
        self._beacons = beacons
        self._distance_map = {abs(a - b): (a, b) for a, b in combinations(beacons, 2)}

    @property
    def uid(self) -> int:
        return self._uid

    @property
    def beacons(self) -> list[Coordinate]:
        return self._beacons

    @property
    def distances(self) -> dict[float | int, tuple[Coordinate, Coordinate]]:
        return self._distance_map
