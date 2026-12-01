def main(filename: str) -> None:
    with open(filename) as f:
        frequency_changes = [int(_) for _ in f.readlines()]

    print(f"The resulting frequency is {sum(frequency_changes)}.")

    frequency = 0
    position = 0
    seen_frequencies = set()
    frequency_changes_length = len(frequency_changes)

    while frequency not in seen_frequencies:
        seen_frequencies.add(frequency)
        frequency += frequency_changes[position]
        position += 1
        position %= frequency_changes_length

    print(f"The first frequency reached twice is {frequency}.")


if __name__ == "__main__":
    main("input.txt")
