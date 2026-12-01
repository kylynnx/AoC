from image import Image


class Tile(Image):
    def __init__(self, uid: int, content: list[str]) -> None:
        super().__init__(content=content)
        self._uid = uid
        self._edges = None

    def __contains__(self, item: str) -> bool:
        reversed_item = "".join(reversed(item))

        return item in self.edges or reversed_item in self.edges

    @property
    def edges(self) -> list[str]:
        if self._edges is None:
            self._edges = [
                self._content[0],  # top edge
                "".join(_[-1] for _ in self._content),  # right edge read top to bottom
                self._content[-1],  # bottom edge
                "".join(_[0] for _ in self._content),  # left edge read top to bottom
            ]
        return self._edges

    @property
    def top(self) -> str:
        return self.edges[0]

    @property
    def right(self) -> str:
        return self.edges[1]

    @property
    def bottom(self) -> str:
        return self.edges[2]

    @property
    def left(self) -> str:
        return self.edges[3]

    @property
    def uid(self) -> int:
        return self._uid

    def flip_horizontally(self) -> None:
        super().flip_horizontally()
        self._edges = None

    def flip_vertically(self) -> None:
        super().flip_vertically()
        self._edges = None

    def turn_clockwise(self) -> None:
        super().turn_clockwise()
        self._edges = None

    def turn_counterclockwise(self) -> None:
        super().turn_counterclockwise()
        self._edges = None
