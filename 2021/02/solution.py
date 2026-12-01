def main(filename: str) -> None:
    with open(filename) as f:
        instructions = [_.strip() for _ in f.readlines()]

    position, position_with_aim = follow_instructions(instructions=instructions)
    horizontal, depth, result = decode_position(position)
    print(f"The submarine ends at position {horizontal} at a depth of {depth} (result: {result})")

    horizontal, depth, result = decode_position(position_with_aim)
    print(f"The submarine ends at position {horizontal} at a depth of {depth} (result: {result})")


def follow_instructions(instructions: list[str], start: complex = 0) -> tuple[complex, complex]:
    position = start
    position_with_aim = start
    aim = 0
    for instruction in instructions:
        direction, amount = instruction.split(" ")
        amount = int(amount)
        match direction:
            case "forward":
                position += amount
                position_with_aim += amount * (1 + 1j * aim)
            case "up":
                aim += amount
                position += 1j * amount
            case "down":
                aim -= amount
                position -= 1j * amount

    return position, position_with_aim


def decode_position(position: complex) -> tuple[int, int, int]:
    horizontal = int(position.real)
    depth = int(abs(position.imag))
    result = horizontal * depth

    return horizontal, depth, result


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
