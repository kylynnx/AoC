def main(filename) -> None:
    with open(filename) as f:
        instructions = [_.strip() for _ in f.readlines()]

    accumulator, seen_instructions, _ = run_instructions(instructions)
    print(f"The accumulator is at {accumulator} when the first loop occurs.")

    changed = None
    for instruction_pointer in seen_instructions:
        instruction = instructions[instruction_pointer]
        changed = instruction_pointer + 1
        if instruction.startswith("jmp"):
            new_instructions = (
                    instructions[:instruction_pointer]
                    + [instructions[instruction_pointer].replace("jmp", "nop")]
                    + instructions[instruction_pointer + 1:]
            )
            accumulator, _, has_halted = run_instructions(new_instructions)
        elif instruction.startswith("nop"):
            new_instructions = (
                    instructions[:instruction_pointer]
                    + [instructions[instruction_pointer].replace("nop", "jmp")]
                    + instructions[instruction_pointer + 1:]
            )
            accumulator, _, has_halted = run_instructions(new_instructions)
        else:
            continue

        if has_halted:
            break

    print(f"Changing the instruction in line {changed} will make the program halt with a value of {accumulator}.")


def run_instructions(instructions: list[str]) -> tuple[int, list[str], bool]:
    accumulator = 0
    pointer = 0

    seen_instructions = []
    while pointer not in seen_instructions and pointer < len(instructions):
        seen_instructions.append(pointer)

        instruction = instructions[pointer]

        if instruction.startswith("nop"):
            pointer += 1
        elif instruction.startswith("acc"):
            accumulator += int(instruction.split(" ")[-1])
            pointer += 1
        else:
            pointer += int(instruction.split(" ")[-1])

    return accumulator, seen_instructions, pointer >= len(instructions)


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
