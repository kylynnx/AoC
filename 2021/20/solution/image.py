class Image:
    def __init__(self, data: list[int], dimension: int) -> None:
        self._data = data
        self._dimension = dimension

    @property
    def data(self) -> list[int]:
        return self._data

    @property
    def dimension(self) -> int:
        return self._dimension

    @property
    def rows(self) -> list[list[int]]:
        return [self._data[row * self._dimension: (row + 1) * self._dimension] for row in range(self.dimension)]

    @property
    def lit_pixels(self) -> int:
        return sum(self._data)

    def __str__(self) -> str:
        image = ""

        for row in range(self.dimension):
            image += "".join(
                ["#" if _ else "." for _ in self._data[row * self._dimension: (row + 1) * self._dimension]]
            )
            image += "\n"

        return image
