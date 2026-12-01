class Point:
    def __init__(self, x: int | str, y: int | str) -> None:
        self.x = int(x)
        self.y = int(y)

    def __sub__(self, other: Point) -> Point:
        return Point(self.x - other.x, self.y - other.y)

    def __add__(self, other: Point) -> Point:
        return Point(self.x + other.x, self.y + other.y)

    def __abs__(self) -> int:
        return abs(self.x) + abs(self.y)

    @property
    def coordinates(self) -> tuple[int, int]:
        return self.x, self.y

    def neighbors(self) -> list[Point]:
        neighbors = [
            Point(self.x - 1, self.y),
            Point(self.x + 1, self.y),
            Point(self.x, self.y - 1),
            Point(self.x, self.y + 1),
        ]

        return neighbors


class NamedPoint(Point):
    def __init__(self, x: int | str, y: int | str, name: str) -> None:
        super().__init__(x=x, y=y)
        self.name = name
