class Point:
    def __init__(self, x: int | str, y: int | str) -> None:
        self._x = int(x)
        self._y = int(y)

    def __sub__(self, other: Point) -> Point:
        return Point(self._x - other._x, self._y - other._y)

    def __add__(self, other: Point) -> Point:
        return Point(self._x + other._x, self._y + other._y)

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __repr__(self) -> str:
        return str(self)

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    @property
    def vector(self) -> tuple[int, int]:
        return self.x, self.y

    def copy(self) -> Point:
        return Point(x=self._x, y=self._y)
