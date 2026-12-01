from math import gcd
from typing import Iterator


class Line:
    def __init__(self, start: complex, end: complex) -> None:
        self._start = start
        self._end = end
        self._points = []
        self._is_diagonal = (start.real != end.real) and (start.imag != end.imag)
        self._set_points()

    def __iter__(self) -> Iterator[complex]:
        return iter(self._points)

    @property
    def is_diagonal(self) -> bool:
        return self._is_diagonal

    def _set_points(self) -> None:
        unit = self._end - self._start
        divisor = gcd(int(unit.real), int(unit.imag))
        unit = unit / divisor

        position = complex(self._start)
        points = []
        while self._end not in points:
            points.append(position)
            position += unit
        self._points = points
