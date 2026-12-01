from itertools import cycle


def main(input_file: str) -> None:
    with open(input_file) as f:
        numbers = [int(_.strip()) for _ in f.readlines()]

    result = decrypt(numbers, rounds=1, decryption_key=1)
    print(f"After one round of mixing the result is {result}.")

    result = decrypt(numbers, rounds=10, decryption_key=811589153)
    print(f"The sum of the grove coordinates is {result}.", end="\n\n")


def decrypt(numbers: list[int], rounds: int, decryption_key: int) -> int:
    mixed = [(number * decryption_key, idx) for idx, number in enumerate(numbers)]
    zero_tuple = (0, numbers.index(0))

    queue = cycle(mixed[:])
    mixed_length = len(mixed) - 1

    for _ in range(len(mixed) * rounds):
        current = next(queue)
        position = mixed.index(current)

        movement, _ = current

        mixed.remove(current)
        new_position = (position + movement + mixed_length) % mixed_length
        mixed.insert(new_position, current)

    idx_zero_tuple = mixed.index(zero_tuple)
    return sum([mixed[(idx_zero_tuple + i) % len(mixed)][0] for i in [1000, 2000, 3000]])


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
