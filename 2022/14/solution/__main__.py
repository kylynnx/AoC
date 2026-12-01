from cave import Cave


def main(filename: str) -> None:
    cave = Cave(filename)

    cave.fill_bottomless()
    print(f"This cave can hold {cave.sand_count - 1} grains of sand.")

    cave.fill()
    print(f"Taking the floor into account the cave can hold {cave.sand_count} grains.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
