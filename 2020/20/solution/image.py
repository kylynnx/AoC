class Image:
    def __init__(self, content: list[str]) -> None:
        self._content = content
        self._dimension = len(content)

    @property
    def content(self) -> list[str]:
        return self._content

    @property
    def dimension(self) -> int:
        return self._dimension

    def __str__(self) -> str:
        return "\n".join(self._content) + "\n"

    def count(self, symbol: str) -> int:
        return sum(_.count(symbol) for _ in self._content)

    def flip_horizontally(self) -> None:
        self._content = ["".join(reversed(_)) for _ in self._content]

    def flip_vertically(self) -> None:
        self._content = self._content[::-1]

    def turn_clockwise(self) -> None:
        rotated_content = []
        for new_row in range(len(self._content)):
            rotated_content.append("".join(_[new_row] for _ in self._content[::-1]))

        self._content = rotated_content

    def turn_counterclockwise(self) -> None:
        reversed_content = []
        content_length = len(self._content)
        for new_row in range(content_length):
            reversed_content.append("".join([_[content_length - new_row - 1] for _ in self._content]))

        self._content = reversed_content
