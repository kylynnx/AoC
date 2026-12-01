from itertools import combinations

from magnitude import calculate_magnitude
from snailfish_math import add


def main(input_file: str) -> None:
    with open(input_file) as f:
        snailfish_numbers = [_.strip() for _ in f.readlines()]

    number_combinations = list(combinations(snailfish_numbers, 2))

    result_number = snailfish_numbers.pop(0)

    while snailfish_numbers:
        added = snailfish_numbers.pop(0)
        result_number = add(result_number, added)

    result = calculate_magnitude(result_number)
    print(f"The final sum of the homework sheet is {result}.")

    maximal_magnitude = max(
        max(calculate_magnitude(add(left, right)) for left, right in number_combinations),
        max(calculate_magnitude(add(right, left)) for left, right in number_combinations)
    )
    print(f"The maximal magnitude of adding to snailfish numbers on this homework sheet is {maximal_magnitude}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
