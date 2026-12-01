from rope import Rope
from move import Move


def main(filename: str) -> None:
    rope = Rope(length=2)
    long_rope = Rope(length=10)

    with open(filename) as _f:
        move_strings = [_.strip("\n") for _ in _f.readlines()]

    for move_string in move_strings:
        move = Move(move_string=move_string)
        rope.move(move)
        long_rope.move(move)

    print(f"The tail of the short rope visits {rope.tail_visit_count} positions.")
    print(f"The tail of the long rope visits {long_rope.tail_visit_count} positions.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
