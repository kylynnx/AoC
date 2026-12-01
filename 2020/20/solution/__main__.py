from image_analyzer import ImageAnalyzer
from pattern import Pattern
from puzzle_factory import PuzzleFactory
from puzzle_solver import PuzzleSolver
from tile_factory import TileFactory


def main(filename: str) -> None:
    tile_factory = TileFactory()
    puzzle_factory = PuzzleFactory(tile_factory=tile_factory)
    puzzle = puzzle_factory.create(box=filename)
    print(f"The product of the corner piece UIDs is {puzzle.uid}.")

    solver = PuzzleSolver(puzzle)
    habitat = solver.solved
    sea_monster = Pattern(
        pattern=[
            "..................#",
            "#....##....##....###",
            ".#..#..#..#..#..#.."
        ]
    )

    analyzer = ImageAnalyzer(image=habitat, pattern=sea_monster)
    sea_monster_count = analyzer.count

    print(sea_monster_count)
    water_roughness = habitat.count("#") - sea_monster_count * sea_monster.count("#")
    print(f"The water roughness is {water_roughness}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
