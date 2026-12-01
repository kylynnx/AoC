from itertools import batched

from image import Image
from puzzle import Puzzle
from tile import Tile


class PuzzleNotSolvedException(Exception):
    pass


class PuzzleSolver:
    def __init__(self, puzzle: Puzzle) -> None:
        self._puzzle = puzzle
        self._puzzle_dimension = puzzle.dimension
        self._tile_dimension = puzzle.tile_dimension
        self._solved = None
        self._solved_tiles: list[Tile] | None = None
        self._used_tiles = None

    @property
    def solved(self) -> Image:
        if self._solved is None:
            self._solved = self._solve()

        return self._solved

    def _solve(self) -> Image:
        self._solved_tiles = []
        self._used_tiles = set()

        starting_corner =  self._find_starting_corner()
        self._add_tile(starting_corner)
        self._expand_row(inner_source=self._puzzle.edges, edge_source=self._puzzle.corners)

        for _row in range(self._puzzle_dimension - 2):
            self._build_internal_row()

        left_bottom_edge = self._find_row_start(source=self._puzzle.corners)
        self._add_tile(left_bottom_edge)
        self._expand_row(inner_source=self._puzzle.edges, edge_source=self._puzzle.corners)

        return self._generate_image()

    def _add_tile(self, tile: Tile) -> None:
        self._used_tiles.add(tile.uid)
        self._solved_tiles.append(tile)

    def _expand_row(self, inner_source: list[Tile], edge_source: list[Tile]) -> None:
        edge_to_expand = self._solved_tiles[-1].right

        for _column in range(self._puzzle_dimension - 2):
            next_tile = self._find_matching_tile(edge=edge_to_expand, source=inner_source)
            self._orient_tile_shared_edge_left(shared_edge=edge_to_expand, tile=next_tile)
            self._add_tile(next_tile)
            edge_to_expand = next_tile.right

        next_tile = self._find_matching_tile(edge=edge_to_expand, source=edge_source)
        self._orient_tile_shared_edge_left(shared_edge=edge_to_expand, tile=next_tile)
        self._add_tile(next_tile)

    def _find_matching_tile(self, edge: str, source: list[Tile]) -> Tile:
        matching_tiles = [_ for _ in source if _.uid not in self._used_tiles and edge in _]

        if len(matching_tiles) > 1:
            raise ValueError("Too many matching pieces.")
        elif len(matching_tiles) < 1:
            raise ValueError("No matching piece found.")

        return matching_tiles[0]

    @staticmethod
    def _orient_tile_shared_edge_left(shared_edge: str, tile: Tile) -> None:
        tile_edges = tile.edges

        if shared_edge in tile_edges:
            match tile_edges.index(shared_edge):
                case 0:
                    tile.turn_counterclockwise()
                    tile.flip_vertically()
                case 1:
                    tile.flip_horizontally()
                case 2:
                    tile.turn_clockwise()
                case 3:
                    # Tile already oriented correctly
                    pass
                case _:
                    raise ValueError("Somehow this piece has more than 4 edges.")
        else:
            match tile_edges.index("".join(reversed(shared_edge))):
                case 0:
                    tile.turn_counterclockwise()
                case 1:
                    tile.turn_counterclockwise()
                    tile.turn_counterclockwise()
                case 2:
                    tile.turn_clockwise()
                    tile.flip_vertically()
                case 3:
                    tile.flip_vertically()
                case _:
                    raise ValueError("Somehow this piece has more than 4 edges.")

    @staticmethod
    def _orient_tile_shared_edge_top(shared_edge: str, tile: Tile) -> None:
        tile_edges = tile.edges

        if shared_edge in tile_edges:
            match tile_edges.index(shared_edge):
                case 0:
                    # Tile already oriented correctly
                    pass
                case 1:
                    tile.turn_counterclockwise()
                case 2:
                    tile.flip_vertically()
                case 3:
                    tile.turn_clockwise()
                    tile.flip_horizontally()
                case _:
                    raise ValueError("Somehow this piece has more than 4 edges.")
        else:
            match tile_edges.index("".join(reversed(shared_edge))):
                case 0:
                    tile.flip_horizontally()
                case 1:
                    tile.turn_counterclockwise()
                    tile.flip_horizontally()
                case 2:
                    tile.turn_clockwise()
                    tile.turn_clockwise()
                case 3:
                    tile.turn_clockwise()
                case _:
                    raise ValueError("Somehow this piece has more than 4 edges.")

    def _find_row_start(self, source: list[Tile]) -> Tile:
        shared_edge = self._solved_tiles[-1 * self._puzzle_dimension].bottom
        tile = self._find_matching_tile(edge=shared_edge, source=source)
        self._orient_tile_shared_edge_top(shared_edge=shared_edge, tile=tile)
        return tile

    def _build_internal_row(self) -> None:
        row_start = self._find_row_start(source=self._puzzle.edges)
        self._add_tile(row_start)
        self._expand_row(inner_source=self._puzzle.center, edge_source=self._puzzle.edges)

    def _find_starting_corner(self) -> Tile:
        tile = self._puzzle.corners[0]
        self._used_tiles.add(tile.uid)

        orientation = tuple(self._puzzle.internal_edges.count(_) for _ in tile.edges)
        match orientation:
            case (1, 2, 2, 1):
                # top and left edges unique - piece already oriented correctly
                pass
            case (1, 1, 2, 2):
                # top and right edges unique - turn counterclockwise
                tile.turn_counterclockwise()
            case (2, 2, 1, 1):
                # bottom and left edge unique - turn clockwise
                tile.turn_clockwise()
            case (2, 1, 1, 2):
                # bottom and right edges unique - turn clockwise twice
                tile.turn_clockwise()
                tile.turn_clockwise()
            case _:
                print(orientation)
                print(tile.edges)
                raise ValueError("Impossible orientation for a corner piece.")

        return tile

    def _generate_image(self) -> Image:
        content = []

        if self._solved_tiles is None:
            raise PuzzleNotSolvedException()

        for tiles in batched(self._solved_tiles, self._puzzle_dimension):
            # strip of top and bottom edge
            raw_contents = [_.content[1:-1] for _ in tiles]
            # number of lines reduced by two from stripping edges
            for position in range(self._tile_dimension - 2):
                content.append("".join(_[position][1:-1] for _ in raw_contents))

        return Image(content=content)
