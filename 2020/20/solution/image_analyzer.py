from image import Image
from pattern import Pattern


class ImageAnalyzer:
    def __init__(self, image: Image, pattern: Pattern) -> None:
        self._image = image
        self._pattern = pattern
        self._count = None

    @property
    def count(self) -> int:
        if self._count is None:
            self._count = self._analyze()

        return self._count

    def _analyze(self) -> int:
        _count = self._analyze_cycle()

        if _count > 0:
            return _count

        self._image.flip_horizontally()

        return self._analyze_cycle()

    def _analyze_cycle(self) -> int:
        for _ in range(4):
            _count = self._analyze_step()

            if _count > 0:
                return _count

            self._image.turn_clockwise()

        return 0

    def _analyze_step(self) -> int:
        _count = 0
        for start in range(self._image.dimension - self._pattern.length):
            part = self._image.content[start: start + self._pattern.length]
            _count += self._pattern.count_occurrences(part)

        return _count
