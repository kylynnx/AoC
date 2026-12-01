from cuboid import Cuboid, Point
from instruction import Instruction


def load_instructions(input_file: str) -> list[Instruction]:
    with open(input_file) as f:
        return [Instruction.from_string(_.strip()) for _ in f.readlines()]


def initialization(instructions: list[Instruction]) -> int:
    region = Cuboid(Point(-50, -50, -50), Point(51, 51, 51))
    relevant_instructions = []

    for instruction in instructions:
        if region.get_overlap(instruction.cuboid):
            relevant_instructions.append(instruction)

    return run_instructions(relevant_instructions)


def run_instructions(instructions: list[Instruction]) -> int:
    placed = []
    volume = 0

    for instruction in reversed(instructions):
        if instruction.mode:
            overlaps = []
            for cuboid in placed:
                if (overlap := cuboid.get_overlap(instruction.cuboid)) is not None:
                    overlaps.append(Instruction(True, overlap))

            volume += instruction.cuboid.volume - run_instructions(overlaps)
        placed.append(instruction.cuboid)

    return volume


def main(input_file: str) -> None:
    instructions = load_instructions(input_file)
    lights_after_initialization = initialization(instructions)
    print(f"After initialization {lights_after_initialization} lights are on.")

    total_lights = run_instructions(instructions)
    print(f"In total {total_lights} are turned on by the program.", end="\n\n")


if __name__ == "__main__":
    # This solution heavily inspired by https://github.com/Dullstar/Advent_Of_Code/blob/main/python/year2021/day22.py
    main("../test_minimal.txt")
    main("../test_part_one.txt")
    main("../test_part_two.txt")
    main("../input.txt")
