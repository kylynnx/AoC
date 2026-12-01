import string


def main(filename: str) -> None:
    polymer = ""

    with open(filename, "r") as f:
        polymer = f.read().strip()

    reacted_polymer = react(polymer)
    print(f"After all reactions {len(reacted_polymer)} units remain.")

    polymers = [(len(react(polymer, skip=f"{_.upper()}/{_}")), f"{_.upper()}/{_}") for _ in string.ascii_lowercase]
    polymers.sort()

    length, removed_units = polymers[0]
    print(f"The shortest polymer has length {length}, and is realized by removing all {removed_units} units.")


def react(polymer: str, skip: str | None = None) -> str:
    reacted_polymer = polymer[0]

    for unit in polymer[1:]:
        if skip and unit in skip:
            continue

        try:
            previous_unit = reacted_polymer[-1]
        except IndexError:
            reacted_polymer += unit
            continue

        if (
            (
                unit.islower()
                and previous_unit.isupper()
                and previous_unit.lower() == unit
            )
            or
            (
                unit.isupper()
                and previous_unit.islower()
                and previous_unit.upper() == unit
            )
        ):
                reacted_polymer = reacted_polymer[:-1]
        else:
            reacted_polymer += unit

    return reacted_polymer


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
