from itertools import combinations, permutations

from linear_algebra import Coordinate
from scanner import Scanner
from scanner_analyzer import ScannerAnalyzer
from scanner_map import ScannerMap


class ControlRoom:
    def __init__(self, scanners: list[Scanner], scanner_analyzer: ScannerAnalyzer, final_target_uid: int = 0) -> None:
        self._scanners = scanners
        self._scanner_map = ScannerMap()
        self._beacons = set()
        self._scanner_analyzer = scanner_analyzer
        self._final_target = final_target_uid
        self._scanner_positions: set[Coordinate] = set()
        self._max_scanner_distance = 0

    def get_scanner(self, uid: int) -> Scanner:
        return self._scanners[uid]

    @property
    def beacons(self) -> set[Coordinate]:
        return self._beacons

    @property
    def scanner_positions(self) -> set[Coordinate]:
        return self._scanner_positions

    @property
    def max_scanner_distance(self) -> int:
        if self._max_scanner_distance == 0:
            self._max_scanner_distance = max(
                a.manhattan_distance(b) for a, b in permutations(self._scanner_positions, 2)
            )

        return self._max_scanner_distance

    def analyze_scanner_data(self) -> None:
        self._build_scanner_map()
        self._locate()

    def _build_scanner_map(self) -> None:
        for pair in combinations(self._scanners, 2):
            for source, target in permutations(pair):
                transformation = self._scanner_analyzer.analyze_scanners(source=source, target=target)

                if transformation:
                    self._scanner_map.add_transformation(
                        source=source.uid, target=target.uid, transformation=transformation
                    )
                else:
                    # Only look for the inverse if the original relation exists
                    break

    def _locate(self) -> None:
        beacon_map = {scanner.uid: set(scanner.beacons) for scanner in self._scanners}
        transformation_order = self._scanner_map.get_transformation_order(self._final_target)
        source_set, *transformation_order = transformation_order
        scanner_positions = {scanner.uid: {Coordinate(0, 0, 0)} for scanner in self._scanners}
        handled = set()

        while transformation_order:
            target_set = transformation_order[0]
            del transformation_order[0]

            for source in source_set:
                handled.add(source)
                valid_targets = self._scanner_map.get_targets(source=source).intersection(target_set)
                target = valid_targets.pop()
                for beacon in beacon_map[source]:
                    beacon_map[target].add(self._scanner_map.transform(coordinate=beacon, source=source, target=target))

                for scanner_position in scanner_positions[source]:
                    scanner_positions[target].add(
                        self._scanner_map.transform(coordinate=scanner_position, source=source, target=target)
                    )

            source_set = target_set

        self._beacons.update(beacon_map[self._final_target])
        self._scanner_positions.update(scanner_positions[self._final_target])
