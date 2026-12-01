from elements import Coordinate, Directions
from element_array import ElementArray


def main(filename: str) -> None:
    array = ElementArray(filename=filename)
    array.propagate_beam(entry_direction=Directions.RIGHT, entry_point=Coordinate(x=1, y=1))
    print(f"There are {array.energization} energized tiles.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
