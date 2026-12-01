import regex


class Pattern:
    def __init__(self, pattern: list[str]) -> None:
        self._pattern = pattern
        self._length = len(pattern)

    @property
    def length(self) -> int:
        return self._length

    def is_contained(self, image: list[str]) -> bool:
        return bool(self.count_occurrences(image))

    def count_occurrences(self, image: list[str]) -> int:
        if len(image) != self._length:
            return False

        starts = [
            {_.start() for _ in regex.finditer(pattern=rf"{p}", string=i, overlapped=True)}
            for p, i in zip(self._pattern, image)
        ]
        shared_start = set.intersection(*starts)

        return len(shared_start)

    def count(self, symbol: str) -> int:
        return sum(_.count(symbol) for _ in self._pattern)
