from functools import lru_cache


class BlizzardMap:
    def __init__(self, lines: list[str]) -> None:
        self._blizzards = {}
        self._dim_x = len(lines[0]) - 2
        self._dim_y = len(lines)

        for y, line in enumerate(lines):
            for x, char in enumerate(line[1:-1]):
                if char == ".":
                    continue

                self._blizzards[x + 1j * y] = char

    @property
    def dim_x(self) -> int:
        return self._dim_x

    @property
    def dim_y(self) -> int:
        return self._dim_y

    @lru_cache(maxsize=None)
    def occupied(self, position: complex, time: int) -> bool:
        from_left = (position.real - time) % self._dim_x + position.imag * 1j
        if from_left in self._blizzards and self._blizzards[from_left] == ">":
            return True

        from_right = (position.real + time) % self._dim_x + position.imag * 1j
        if from_right in self._blizzards and self._blizzards[from_right] == "<":
            return True

        from_above = position.real + ((position.imag - time) % self._dim_y) * 1j
        if from_above in self._blizzards and self._blizzards[from_above] == "v":
            return True

        from_below = position.real + ((position.imag + time) % self._dim_y) * 1j
        return from_below in self._blizzards and self._blizzards[from_below] == "^"
