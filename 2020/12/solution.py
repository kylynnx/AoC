from enum import Enum


class HasKeyEnum(Enum):
    @classmethod
    def has_key(cls, name) -> bool:
        return name in cls.__members__


class Direction(HasKeyEnum):
    N = 1j
    E = 1
    S = -1j
    W = -1


class TurnDirection(HasKeyEnum):
    L = 1j
    R = -1j


def main(filename: str) -> None:
    with open(filename) as f:
        instructions = [_.strip() for _ in f.readlines()]

    destination_direct = follow_instructions_directly(instructions)
    print(f"Following the instructions directly would lead the ship to a distance of {destination_direct} units.")

    destination_waypoint = follow_instructions_using_waypoint(instructions, initial_waypoint=10 + 1j)
    print(f"Using the waypoint method the ship arrives at a distance of {destination_waypoint} units.")


def follow_instructions_directly(instructions: list[str]) -> int:
    position = 0
    direction = Direction.E.value

    for instruction in instructions:
        name = instruction[0]
        value = int(instruction[1:])

        if Direction.has_key(name):
            position += Direction[name].value * value
        elif TurnDirection.has_key(name):
            direction *= TurnDirection[name].value ** (value // 90)
        else:
            position += value * direction

    return int(abs(position.real) + abs(position.imag))


def follow_instructions_using_waypoint(instructions: list[str], initial_waypoint: complex) -> int:
    position = 0
    waypoint = initial_waypoint

    for instruction in instructions:
        name = instruction[0]
        value = int(instruction[1:])

        if Direction.has_key(name):
            waypoint += Direction[name].value * value
        elif TurnDirection.has_key(name):
            waypoint *= TurnDirection[name].value ** (value // 90)
        else:
            position += value * waypoint

    return int(abs(position.real) + abs(position.imag))


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
