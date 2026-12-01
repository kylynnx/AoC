def main(filename: str) -> None:
    with open(filename, "r") as _f:
        elves_config = _f.read()

    elves = []
    for elf_config in elves_config.split("\n\n"):
        elves.append(sum([int(_) for _ in elf_config.split("\n")]))

    print(f"The elf with the most calories carries {max(elves)} calories.")

    elves.sort(reverse=True)

    print(f"The top three elves carry {sum(elves[:3])} calories.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
