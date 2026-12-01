from linear_algebra import Coordinate, Transformation


class ScannerMap:
    def __init__(self):
        self._transforms_from_to: dict[int, dict[int, Transformation]] = {}

    def contains(self, scanner_uid: int) -> bool:
        return scanner_uid in self._transforms_from_to

    def transform(self, coordinate: Coordinate, source: int, target: int) -> Coordinate:
        if source in self._transforms_from_to and target in self._transforms_from_to[source]:
            return self._transforms_from_to[source][target].apply(coordinate)

        raise ValueError("Unknown transformation")

    def add_transformation(self, source: int, target: int, transformation: Transformation) -> None:
        if source not in self._transforms_from_to:
            self._transforms_from_to[source] = {}

        self._transforms_from_to[source][target] = transformation

    def get_targets(self, source: int) -> set[int]:
        return set(self._transforms_from_to[source].keys())

    def get_transformation_order(self, final_target: int) -> list[set[int]]:
        dangling_sources = set(self._transforms_from_to.keys())
        transformation_order = [{final_target}]
        dangling_sources.remove(final_target)

        while dangling_sources:
            new_targets = {
                source for source in dangling_sources
                if any(target in transformation_order[-1] for target in self._transforms_from_to[source])
            }
            dangling_sources.difference_update(new_targets)
            transformation_order.append(new_targets)

        return transformation_order[::-1]
