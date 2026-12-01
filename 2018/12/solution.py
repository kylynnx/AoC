import re


def main(filename: str, generations: int, aeons: int) -> None:
    with open(filename) as f:
        initial_description, rules_text = f.read().split("\n\n")
    state = load_initial_state(initial_description)
    rules = load_rules(rules_text)
    min_position = 0

    for generation in range(generations):
        state, min_position = evolve(state=state, rules=rules, min_position=min_position)

    pot_sum = calculate_pot_sum(state=state, min_position=min_position)
    print(f"After {generations} generations the sum of all pots containing a plant is {pot_sum}.")

    last_three_changes = [0, 0, 0, 0, 0]
    previous_sum = 0
    linear_generation = generations

    while True:
        linear_generation += 1
        state, min_position = evolve(state=state, min_position=min_position, rules=rules)
        pot_sum = calculate_pot_sum(state=state, min_position=min_position)

        last_three_changes.pop(0)
        last_three_changes.append(pot_sum - previous_sum)

        if len(set(last_three_changes)) == 1:
            break

        previous_sum = pot_sum

    huge_pot_sum = (aeons - linear_generation) * last_three_changes[0] + pot_sum
    print(f"After {aeons} generations that sum will be {huge_pot_sum}")


def load_initial_state(description: str) -> str:
    re_match = re.match(r"^initial state: ([#.]+)$", description)

    if re_match is None:
        raise ValueError(f"Invalid initial state: {description}")

    return re_match.group(1)


def load_rules(rules_text: str) -> dict[str, str]:
    rules = {}
    for rule_text in rules_text.split("\n"):
        re_match = re.match(r"^([#.]+) => ([#.]+)$", rule_text)

        if re_match is None:
            raise ValueError(f"Invalid rule text: {rule_text}")

        rules[re_match.group(1)] = re_match.group(2)

    return rules


def evolve(state: str, rules: dict, min_position: int) -> tuple[str, int]:
    evolved_state = ""
    min_position -= 2
    for start in range(-4, len(state)):
        pots = state[max(start, 0):start + 5]

        if start < 0:
            pots = pots.rjust(5, ".")

        if len(pots) < 5:
            pots = pots.ljust(5, ".")

        evolved_state += rules[pots] if pots in rules else "."

    empty_pots = 0
    while evolved_state[empty_pots] == ".":
        empty_pots += 1

    min_position += empty_pots
    evolved_state = evolved_state.strip(".")

    return evolved_state, min_position


def calculate_pot_sum(state: str, min_position: int) -> int:
    pot_sum = 0
    position = min_position

    for pot in state:
        if pot == "#":
            pot_sum += position
        position += 1

    return pot_sum


if __name__ == "__main__":
    assert calculate_pot_sum("#....##....#####...#######....#.#..##.", min_position=-2) == 325
    main("test.txt", generations=20, aeons=50000000000)
    main("input.txt", generations=20, aeons=50000000000)
