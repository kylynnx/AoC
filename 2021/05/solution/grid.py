from collections import defaultdict

from line import Line


def get_complex(s: str) -> complex:
    r, i = s.split(',')
    return complex(int(r), int(i))


class Grid:
    def __init__(self, filename: str) -> None:
        with open(filename) as f:
            lines = [_.strip() for _ in f.readlines()]

        self._vents = []
        for line in lines:
            start, end = line.split(' -> ')
            start = get_complex(start)
            end = get_complex(end)
            self._vents.append(Line(start=start, end=end))

        self._vent_points = defaultdict(int)

    @property
    def dangerous_areas(self) -> int:
        return len([count for count in self._vent_points.values() if count >= 2])

    def consider_vents(self, include_non_diagonal: bool = True, include_diagonal: bool = False) -> None:
        for line in self._vents:
            if not include_diagonal and line.is_diagonal:
                continue

            if not include_non_diagonal and not line.is_diagonal:
                continue

            for point in line:
                self._vent_points[point] += 1
