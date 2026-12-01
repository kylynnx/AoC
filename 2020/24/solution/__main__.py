from instruction_reader import InstructionReader
from tile_floor import TileFloor


def main(input_file: str) -> None:
    with open(input_file, "r") as f:
        instructions_strings  = [_.strip() for _ in f.readlines()]

    instructions = [InstructionReader.read(_) for _ in instructions_strings]
    floor = TileFloor()
    floor.follow_instructions(instructions)
    print(f"After following the instructions {floor.black_tile_count} are flipped to black.")

    floor.evolve(days=100)
    print(f"After 100 days {floor.black_tile_count} are flipped to black.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
