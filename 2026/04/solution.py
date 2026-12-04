def main(filename: str) -> None:
    with open(filename) as f:
        barcodes = [_.strip() for _ in f.readlines()]

    instructions = sum([calculate_minimal_instructions(_) for _ in barcodes])
    print(f"The minimal instructions to print all barcodes is {instructions}.")

    huge_barcode = "".join(barcodes)
    instructions = calculate_minimal_instructions(huge_barcode)
    print(f"For the huge barcode the minimal instruction length is {instructions}.")


def calculate_minimal_instructions(barcode: str) -> int:
    illegible_set = {"?"}

    for instructions in range(1, len(barcode)):
        valid = True
        for offset in range(instructions):
            if len(set(barcode[offset::instructions]) - illegible_set) > 1:
                valid = False
                break

        if valid:
            return instructions

    return len(barcode)


def determine_pattern(barcode: str, instructions: int, default_color: str = "r") -> str:
    pattern = barcode[:instructions]

    return pattern.replace("?", default_color)


if __name__ == "__main__":
    main("test_part_one.txt")
    main("test_part_two.txt")
    main("input.txt")
