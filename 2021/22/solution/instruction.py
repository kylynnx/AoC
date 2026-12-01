from cuboid import Cuboid, Point


def _load_cuboid(x_range: str, y_range: str, z_range: str) -> Cuboid:
    x_min, x_max = [int(_) for _ in x_range[2:].split("..")]
    y_min, y_max = [int(_) for _ in y_range[2:].split("..")]
    z_min, z_max = [int(_) for _ in z_range[2:].split("..")]

    return Cuboid(bottom_left=Point(x_min, y_min, z_min), top_right=Point(x_max + 1, y_max + 1, z_max + 1))


class Instruction:
    def __init__(self, mode: bool, cuboid: Cuboid) -> None:
        self._cuboid = cuboid
        self._mode = mode

    @classmethod
    def from_string(cls, instruction: str) -> Instruction:
        mode, ranges = instruction.split(" ")
        mode = mode == "on"

        x_range, y_range, z_range = ranges.split(",")
        cuboid = _load_cuboid(x_range, y_range, z_range)

        return cls(mode=mode, cuboid=cuboid)

    @property
    def mode(self) -> bool:
        return self._mode

    @property
    def cuboid(self) -> Cuboid:
        return self._cuboid
