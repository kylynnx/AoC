from itertools import combinations


def main(filename: str, preamble_length: int) -> None:
    with open(filename) as f:
        numbers = [int(_) for _ in f.readlines()]

    broken_index = find_broken_index(numbers=numbers, preamble_length=preamble_length)
    print(f"The first number to break the pattern is {numbers[broken_index]}.")

    start, length, weakness = find_encryption_weakness(numbers=numbers, broken_index=broken_index)
    print(f"The weakness in this encrypted file is {weakness}. It occurs at position {start} with length {length}.")


def find_broken_index(numbers: list[int], preamble_length: int) -> int:
    current = preamble_length
    while current < len(numbers):
        if all(
            numbers[current] != sum(combination)
            for combination in combinations(numbers[current - preamble_length: current], 2)
        ):
            break
        current += 1

    return current


def find_encryption_weakness(numbers: list[int], broken_index: int) -> tuple[int, int, int]:
    search_index = broken_index - 1
    weakness =numbers[broken_index]

    while numbers[search_index] + numbers[search_index - 1] > weakness:
        search_index -= 1

    while search_index >= 2:
        length = 2
        while length <= search_index and sum(numbers[search_index - length: search_index + 1]) != weakness:
            length += 1

        if search_index >= length:
            summands = numbers[search_index - length: search_index + 1]
            return search_index - length, length, min(summands) + max(summands)

        search_index -= 1

    return -1, -1, 0


if __name__ == "__main__":
    main("test.txt", preamble_length=5)
    main("input.txt", preamble_length=25)
