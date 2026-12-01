from named_point import Point


class Region:
    def __init__(self, center: Point, coordinates: list[Point], max_distance: int) -> None:
        self.coordinates = coordinates
        self.max_distance = max_distance
        self.points = set(_.coordinates for _ in [center])
        self._added_previously = [center]

    @property
    def area(self) -> int:
        return len(self.points)

    def grow(self) -> None:
        while self._added_previously:
            added = set()

            for point in self._added_previously:
                for neighbor in point.neighbors():
                    if neighbor.coordinates in self.points:
                        continue

                    if self.check_distance(neighbor):
                        added.add(neighbor.coordinates)
                        self.points.add(neighbor.coordinates)

            self._added_previously = [Point(*_) for _ in added]

    def check_distance(self, point: Point) -> bool:
        return sum(abs(point - _) for _ in self.coordinates) < self.max_distance
