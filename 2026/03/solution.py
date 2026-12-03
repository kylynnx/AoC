def main(filename: str) -> None:
    trees = load_trees(filename)

    squares, rotated_squares = count_squares(trees=trees)
    print(f"There are {squares} squares of trees.")
    print(f"Allowing for rotated squares there are {rotated_squares} squares.")


def load_trees(filename: str) -> set[complex]:
    with open(filename) as f:
        lines = [_.strip() for _ in f.readlines()]


    trees = set()

    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == "#":
              trees.add(x + 1j * y)

    return trees


def count_squares(trees: set[complex]) -> tuple[int, int]:
    squares = 0
    rotated_squares = 0

    for top_left in trees:
        for top_right in trees:
            manhattan_vector = (top_right - top_left)

            if manhattan_vector.real <= 0 or manhattan_vector.imag < 0:
                # prevent double counting
                continue

            manhattan_vector *= -1j

            bottom_left = top_left + manhattan_vector
            if bottom_left not in trees:
                continue

            bottom_right = top_right + manhattan_vector
            if bottom_right not in trees:
                continue

            squares += manhattan_vector.real == 0
            rotated_squares += 1

    return squares, rotated_squares


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
