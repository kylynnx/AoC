class BlockBase:
    def __init__(self, start_x: int, end_x: int, start_y: int, end_y: int) -> None:
        self._fields = set()

        for x in range(start_x, end_x + 1):
            for y in range(start_y, end_y + 1):
                self._fields.add((x, y))

    @property
    def fields(self) -> set[tuple[int, int]]:
        return self._fields

    def overlap(self, other: BlockBase) -> bool:
        return any([_ in other.fields for _ in self._fields])
