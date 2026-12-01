class Point:
    def __init__(self, coordinates: tuple[int, ...]) -> None:
        self.coordinates = coordinates
        self._dimension = len(self.coordinates)

    def __add__(self, other: Point) -> Point:
        return Point(tuple(s + o for s, o in zip(self.coordinates, other.coordinates)))

    def __repr__(self) -> str:
        return "(" +  ", ".join(str(_) for _ in self.coordinates) + ")"

    def __hash__(self) -> int:
        return hash(self.coordinates)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented

        return self.coordinates == other.coordinates
