from block_base import BlockBase


class Block:
    def __init__(self, base: BlockBase, height: int, length: int) -> None:
        self._base = base
        self._height = height
        self._length = length

    @property
    def height(self) -> int:
        return self._height

    @height.setter
    def height(self, value: int) -> None:
        self._height = value

    @property
    def length(self) -> int:
        return self._length

    @property
    def base(self) -> BlockBase:
        return self._base

    def __lt__(self, other: Block) -> bool:
        return self._height < other.height
