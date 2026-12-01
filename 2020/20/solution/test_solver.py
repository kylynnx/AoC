import random

from tile import Tile
from puzzle import Puzzle
from puzzle_solver import PuzzleSolver


def test_solve() -> None:
    test_tiles = [
        Tile(
            uid=1,
            content=["s.0", "1a1", "..1"]
        ),
        Tile(
            uid=2,
            content=["0#1", "1b2", "1.2"]
        ),
        Tile(
            uid=3,
            content=["1-0", "2c1", "2.."]
        ),
        Tile(
            uid=4,
            content=["..1", "3d3", "..3"]
        ),
        Tile(
            uid=5,
            content=["1.2", "3e4", "3.4"]
        ),
        Tile(
            uid=6,
            content=["2..", "4f4", "4.."]
        ),
        Tile(
            uid=7,
            content=["..3", "7g5", "..5"]
        ),
        Tile(
            uid=8,
            content=["3.4", "5h6", "5.6"]
        ),
        Tile(
            uid=9,
            content=["4..", "6i9", "6.."]
        )
    ]

    for i in range(1000):
        tn = random.choice(test_tiles)

        if random.random() > 0.95:
            op = random.randint(0, 3)
            match op:
                case 0:
                    tn.flip_horizontally()
                case 1:
                    tn.turn_clockwise()
                case 2:
                    tn.turn_counterclockwise()
                case 3:
                    tn.flip_vertically()
    test_puzzle = Puzzle(
        tiles=test_tiles,
    )
    assert test_puzzle.uid == 189
    test_solver = PuzzleSolver(test_puzzle)
    solved = test_solver.solved

    assert str(solved) in [
        "abc\ndef\nghi\n",
        "cba\nfed\nihg\n",
        "ghi\ndef\nabc\n"
        
        "cfi\nbeh\nadg\n",
        "ifc\nheb\ngda\n",
        "adg\nbeh\ncfi\n",
    ]


if __name__ == "__main__":
    test_solve()
