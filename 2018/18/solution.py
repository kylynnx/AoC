from enum import Enum
from typing import NamedTuple

type PlainState = dict[Point, AcreState]


class AcreState(Enum):
    OPEN = "."
    TREES = "|"
    LUMBERYARD = "#"


class Point(NamedTuple):
    x: int
    y: int

    def __add__(self, other: object) -> Point:
        if not isinstance(other, Point):
            return NotImplemented

        return Point(self.x + other.x, self.y + other.y)

    def neighbors(self) -> list[Point]:
        return [
            Point(self.x - 1, self.y),
            Point(self.x + 1, self.y),
            Point(self.x, self.y - 1),
            Point(self.x, self.y + 1),
            Point(self.x - 1, self.y + 1),
            Point(self.x - 1, self.y - 1),
            Point(self.x + 1, self.y + 1),
            Point(self.x + 1, self.y - 1),
        ]


def main(filename: str) -> None:
    plain = {}
    with open(filename, "r") as f:
        lines = [_.strip() for _ in f.readlines()]

    for y, line in enumerate(lines):
        for x, acre in enumerate(line):
            plain[Point(x, y)] = AcreState(acre)

    dimension = len(lines)
    plain_string= get_plain_string(plain=plain, dimension=dimension)
    resources = {0: get_resource_value(plain)}
    plains  = {0: plain_string}
    seen_plains = {plain_string}

    for t in range(1, 11):
        plain = iterate_plain(plain)
        resources[t] = get_resource_value(plain)
        plains[t] =  get_plain_string(plain=plain, dimension=dimension)

    resource_value = get_resource_value(plain)
    print(f"After ten minutes the resource value is {resource_value}.")

    t_end = None
    plain_end = None

    for t in range(11, 1001):
        plain = iterate_plain(plain)
        resources[t] = get_resource_value(plain)
        plain_string = get_plain_string(plain=plain, dimension=dimension)

        if plain_string in seen_plains:
            t_end = t
            plain_end = plain_string
            break

        plains[t] = plain_string
        seen_plains.add(plain_string)

    if t_end is None or plain_end is None:
        return

    t_start = max(t for t, p in plains.items() if p == plain_end)
    huge_time = 1000000000
    cycle_length = t_end - t_start
    minutes_in_cycles = huge_time - t_start
    end_state = minutes_in_cycles % cycle_length

    print(f"After {huge_time} minutes the resource value will be {resources[t_start + end_state]}.")


def iterate_plain(plain: PlainState) -> PlainState:
    new_plain = {}

    for point, state in plain.items():
        new_state = state

        if state == AcreState.OPEN:
            if count_adjacent_states_for_position(position=point, state=AcreState.TREES, plain=plain) >= 3:
                new_state = AcreState.TREES
        elif state == AcreState.TREES:
            if count_adjacent_states_for_position(position=point, state=AcreState.LUMBERYARD, plain=plain) >= 3:
                new_state = AcreState.LUMBERYARD
        else:
            if (
                count_adjacent_states_for_position(position=point, state=AcreState.LUMBERYARD, plain=plain) > 0
                and count_adjacent_states_for_position(position=point, state=AcreState.TREES, plain=plain) > 0
            ):
                new_state = AcreState.LUMBERYARD
            else:
                new_state = AcreState.OPEN

        new_plain[point] = new_state

    return new_plain


def count_adjacent_states_for_position(position: Point, state: AcreState, plain: PlainState) -> int:
    state_count = 0

    for neighbor in position.neighbors():
        if neighbor not in plain:
            continue

        state_count += (plain[neighbor] == state)

    return state_count


def get_resource_value(plain: PlainState) -> int:
    lumberyard_count = sum(_ == AcreState.LUMBERYARD for _ in plain.values())
    trees_count = sum(_ == AcreState.TREES for _ in plain.values())
    resource_value = lumberyard_count * trees_count

    return resource_value


def get_plain_string(plain: PlainState, dimension: int) -> str:
    plain_string = ""
    for y in range(dimension):
        for x in range(dimension):
            plain_string += plain[Point(x, y)].value
    return plain_string


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
