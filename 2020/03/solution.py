def main(filename: str) -> None:
    with open(filename) as f:
        lines = [_.strip() for _ in f.readlines()]

    grid = {}

    dimension_x = len(lines[0])
    dimension_y = len(lines)
    for y, line in enumerate(lines):
        for x, position in enumerate(line):
            grid[x + y * 1j] = (position == "#")

    tree_count = count_trees_on_line(grid=grid, dimension_x=dimension_x, dimension_y=dimension_y, slope=3 + 1j)
    print(f"On the r3d1 slope are {tree_count} trees.")

    for slope in [1 + 1j, 5 + 1j, 7 + 1j, 1 + 2j]:
        tree_count *= count_trees_on_line(grid=grid, dimension_x=dimension_x, dimension_y=dimension_y, slope=slope)

    print(f"Taking the product of all tree counts on the given slopes is {tree_count}.")


def count_trees_on_line(grid: dict[complex, bool], dimension_x: int, dimension_y: int, slope: complex) -> int:
    position = 0
    trees = 0

    while position.imag < dimension_y:
        trees += grid[position]
        position = int(position.real + slope.real) % dimension_x + (position.imag + slope.imag) * 1j

    return trees


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
