from grid import Grid


def main(filename: str) -> None:
    grid = Grid(filename=filename)
    grid.consider_vents(include_non_diagonal=True, include_diagonal=False)
    print(f"There are {grid.dangerous_areas} dangerous areas.")

    grid.consider_vents(include_non_diagonal=False, include_diagonal=True)
    print(f"Taking diagonals into account, there are {grid.dangerous_areas} dangerous areas.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
