from typing import NamedTuple


class Dot(NamedTuple):
    x: int
    y: int


class Paper:
    def __init__(self, dots: set[Dot]) -> None:
        self._dots = dots

    def __repr__(self) -> str:
        lines = []
        width = max(_.x for _ in self._dots) + 1
        depth = max(_.y for _ in self._dots) + 1

        for y in range(-1, depth + 1):
            line = ""
            for x in range(-1, width + 1):
                line += "#" if (x, y) in self._dots else "."
            lines.append(line)

        return "\n".join(lines)

    @property
    def dot_count(self) ->  int:
        return len(self._dots)

    def fold(self, instruction: str) -> None:
        *_, information = instruction.split(" ")
        direction, value = information.split("=")
        value = int(value)

        if direction == "x":
            self._fold_left(x=value)
        else:
            self._fold_up(y=value)

    def _fold_up(self, y: int) -> None:
        new_dots = {dot for dot in self._dots if dot.y < y}

        for dot in [d for d in self._dots if d.y > y]:
            new_dots.add(Dot(x=dot.x, y=2 * y - dot.y))

        self._dots = new_dots

    def _fold_left(self, x: int) -> None:
        new_dots = {dot for dot in self._dots if dot.x < x}

        for dot in [d for d in self._dots if d.x > x]:
            new_dots.add(Dot(x=2 * x - dot.x, y=dot.y))

        self._dots = new_dots


def main(filename: str) -> None:
    with open(filename) as f:
        raw_dots, raw_instructions = f.read().split("\n\n")

    dots = set()
    for dot in raw_dots.split("\n"):
        a, b = dot.split(",")
        dots.add(Dot(int(a), int(b)))

    instructions = [_.strip() for _ in raw_instructions.split("\n")]
    first_instruction, instructions = instructions[0], instructions[1:]

    paper = Paper(dots)
    paper.fold(instruction=first_instruction)
    print(f"After one fold there are {paper.dot_count} visible dots.")

    for instruction in instructions:
        paper.fold(instruction=instruction)

    print(paper)


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
