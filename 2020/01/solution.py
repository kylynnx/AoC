from itertools import combinations
from math import prod


def main(filename: str) -> None:
    with open(filename) as f:
        expenses = [int(_) for _ in f.readlines()]

    product = get_expenses_product(expenses, length=2)
    print(f"The two entries that sum to 2020 multiplied are {product}.")

    product = get_expenses_product(expenses, length=3)
    print(f"For three entries the product is {product}.")


def get_expenses_product(expenses: list[int], length: int) -> int | None:
    for entries in combinations(expenses, length):
        if sum(entries) == 2020:
            return prod(entries)

    return None


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
