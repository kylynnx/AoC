from puzzle import Puzzle
from tile_factory import TileFactory


class PuzzleFactory:
    def __init__(self, tile_factory: TileFactory) -> None:
        self._tile_factory = tile_factory

    def create(self, box: str) -> Puzzle:
        with open(box) as f:
            content = f.read()

        tile_data = [_ for _ in content.split("\n\n")]
        tiles = [self._tile_factory.create(_) for _ in tile_data]
        return Puzzle(tiles=tiles)
