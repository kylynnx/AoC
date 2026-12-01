from collections import defaultdict


def main(filename: str) -> None:
    with open(filename) as f:
        lines = [_.strip() for _ in f.readlines()]

    letter_map = defaultdict(list)
    for line in lines:
        for index, letter in enumerate(line):
            letter_map[index].append(letter)

    max_message = [None] * (max(letter_map.keys()) + 1)
    min_message = [None] * (max(letter_map.keys()) + 1)

    for position, letters in letter_map.items():
        unique_letters = set(letters)
        letter_string = "".join(letters)
        letter_counts = {letter: letter_string.count(letter) for letter in unique_letters}
        letter_count_lookup = {v:k for k, v in letter_counts.items()}

        max_letter_count = max(letter_counts.values())
        max_letter = letter_count_lookup[max_letter_count]
        max_message[position] = max_letter

        min_letter = min(letter_counts.values())
        min_letter = letter_count_lookup[min_letter]
        min_message[position] = min_letter

    print(f"Error-corrected message: '{"".join(max_message)}'.")
    print(f"Original message: '{"".join(min_message)}'")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
