import re

from instruction import Instruction
from machine import Machine


def main(filename: str) -> None:
    with open(filename) as f:
        pointer_declaration, *instruction_strings = [_.strip() for _ in f.readlines()]
    pointer = get_pointer_register(pointer_declaration)
    instructions = [Instruction(_) for _ in instruction_strings]

    machine = Machine(pointer=pointer, instructions=instructions)
    machine.run()
    print(f"When the machine halts register '0' is at value: {machine.get_register(0)}.")

    number = 4 * 19 * 11 + (22 + 3)
    number += (27 * 28 + 29) * 30 * 14 * 32
    divisor_sum = get_divisor_sum(number)
    print(f"When the background process register '0' shows {divisor_sum}.")


def get_pointer_register(pointer_declaration: str) -> int:
    re_match = re.match(r"^#ip (\d)", pointer_declaration)

    if re_match is None:
        raise ValueError(f"Invalid pointer declaration: {pointer_declaration}")

    return int(re_match.group(1))


def get_divisor_sum(number: int) -> int:
    divisor_sum = 0

    for divisor in range(1, number + 1):
        if number % divisor == 0:
            divisor_sum += divisor

    return divisor_sum


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
