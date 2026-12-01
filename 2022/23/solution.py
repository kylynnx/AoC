def load_elves(input_file: str) -> set[complex]:
    with open(input_file) as f:
        lines = [_.strip() for _ in f.readlines()]

    elves = set()
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == "#":
                elves.add(x + 1j * y)

    return elves


def main(input_file: str, rounds: int = 10) -> None:
    elves = load_elves(input_file)
    neighbor_map = {}
    neighbor_option_lookup = {}
    directions = {
        "N": -1j,
        "S": 1j,
        "E": 1,
        "W": -1,
        "NW": -1 - 1j,
        "SW": -1 + 1j,
        "NE": 1 - 1j,
        "SE": 1 + 1j,
    }
    options = ["N", "S", "W", "E"]
    options_lookup = {
        "N" :(directions["N"], directions["NE"], directions["NW"]),
        "S": (directions["S"], directions["SE"], directions["SW"]),
        "W": (directions["W"], directions["SW"], directions["NW"]),
        "E": (directions["E"], directions["SE"], directions["NE"]),
    }

    moving = True
    simulated_round = 0

    while moving:
        simulated_round += 1
        proposed_positions = {}
        new_elves = set()
        moving = False

        for elf in elves:
            if elf in neighbor_map:
                neighbors = neighbor_map[elf]
            else:
                neighbors = set(elf + _ for _ in directions.values())
                neighbor_map[elf] = neighbors

            neighbor_count = len(neighbors.intersection(elves))

            if neighbor_count == 0:
                new_elves.add(elf)
                continue

            for option_name in options:
                if (elf, option_name) in neighbor_option_lookup:
                    checks = neighbor_option_lookup[(elf, option_name)]
                else:
                    checks = set(elf + _ for _ in options_lookup[option_name])
                    neighbor_option_lookup[(elf, option_name)] = checks

                if len(checks.intersection(elves)) == 0:
                    proposed_positions[elf] = elf + directions[option_name]
                    break

            if elf not in proposed_positions:
                new_elves.add(elf)

        all_proposals = list(proposed_positions.values())
        for elf, proposed_position in proposed_positions.items():
            if all_proposals.count(proposed_position) == 1:
                new_elves.add(proposed_position)
                moving = True
            else:
                new_elves.add(elf)

        elves = new_elves
        options = options[1:] + [options[0]]

        if simulated_round == rounds:
            x = max(_.real for _ in elves) - min(_.real for _ in elves) + 1
            y = max(_.imag for _ in elves) - min(_.imag for _ in elves) + 1
            print(f"After {rounds} rounds the number of empty spaces is {int(x * y) - len(elves)}.")

    print(f"The elves stop moving after {simulated_round} rounds.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
