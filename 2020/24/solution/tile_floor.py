from collections import defaultdict

from hex_coordinate import HexCoordinate, Direction


class TileFloor:
    def __init__(self, reference: HexCoordinate | None = None) -> None:
        self._grid: dict[tuple[int, int, int], bool] = defaultdict(bool)
        self._reference = HexCoordinate(q=0, r=0, s=0) if reference is None else reference
        self._neighbors: dict[tuple[int, int, int], list[tuple[int, int, int]]] = {}

    @property
    def black_tile_count(self) -> int:
        return sum(self._grid.values())

    def _flip_tile(self, coordinate: HexCoordinate | tuple[int, int, int]) -> None:
        if not isinstance(coordinate, tuple):
            coordinate = coordinate.coordinates

        current_state = self._grid[coordinate]
        self._grid[coordinate] = not current_state

    def _find_tile(self, instructions: list[str]) -> HexCoordinate:
        new_tile = HexCoordinate(*self._reference.coordinates)
        for instruction in instructions:
            new_tile += Direction[instruction].value
        return new_tile

    def follow_instructions(self, work: list[list[str]]) -> None:
        for item in work:
            tile = self._find_tile(item)
            self._flip_tile(tile)

    def _get_neighbors(self, coordinate: tuple[int, int, int]) -> list[tuple[int, int, int]]:
        if coordinate not in self._neighbors:
            self._neighbors[coordinate] = HexCoordinate(*coordinate).neighbours

        return self._neighbors[coordinate]

    def _evolve_one_day(self) -> None:
        black_tiles = [c for c, color in self._grid.items() if color]
        tiles_to_flip = set()
        white_tiles = set()

        for black_tile in black_tiles:
            neighbors = self._get_neighbors(black_tile)
            black_neighbors = [_ for _ in neighbors if self._grid[_]]
            white_tiles.update(_ for _ in neighbors if _ not in black_neighbors)

            if len(black_neighbors) == 0 or len(black_neighbors) > 2:
                tiles_to_flip.add(black_tile)

        for white_tile in white_tiles:
            black_neighbors = [_ for _ in self._get_neighbors(white_tile) if self._grid[_]]
            if len(black_neighbors) ==2:
                tiles_to_flip.add(white_tile)

        for tile in tiles_to_flip:
            self._flip_tile(tile)

    def evolve(self, days: int) -> None:
        for _ in range(days):
            self._evolve_one_day()
