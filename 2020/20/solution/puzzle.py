from math import prod, sqrt

from tile import Tile


class Puzzle:
    def __init__(self, tiles: list[Tile]) -> None:
        self._tiles = tiles
        self._corners = None
        self._edges = None
        self._center = None
        self._uid = None
        self._internal_edges = None
        self._tile_dimension = tiles[0].dimension
        self._dimension = int(sqrt(len(tiles)))

    @property
    def center(self) -> list[Tile]:
        if self._center is None:
            self._sort_tiles()

        return self._center

    @property
    def corners(self) -> list[Tile]:
        if self._corners is None:
            self._sort_tiles()

        return self._corners

    @property
    def dimension(self) -> int:
        return self._dimension

    @property
    def edges(self) -> list[Tile]:
        if self._edges is None:
            self._sort_tiles()

        return self._edges

    @property
    def internal_edges(self) -> list[str]:
        if self._internal_edges is None:
            self._sort_tiles()

        return self._internal_edges

    @property
    def tile_dimension(self) -> int:
        return self._tile_dimension

    @property
    def uid(self) -> int:
        if self._uid is None:
            self._uid = prod(_.uid for _ in self.corners)

        return self._uid

    def _sort_tiles(self) -> None:
        self._center = []
        self._edges = []
        self._corners = []
        self._internal_edges  = []

        for tile in self._tiles:
            unique_edge_count = 0

            for edge in tile.edges:
                unique_edge_count += all(edge not in comp for comp in self._tiles if tile != comp)
                self._internal_edges.append(edge)
                self._internal_edges.append("".join(reversed(edge)))

            match unique_edge_count:
                case 0:
                    self._center.append(tile)
                case 1:
                    self._edges.append(tile)
                case 2:
                    self._corners.append(tile)
                case _:
                    raise ValueError("This tile does not belong to this puzzle!")
