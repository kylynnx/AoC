from enum import Enum


class ObjectType(Enum):
    ROUND_ROCK = "O"
    CUBE_ROCK = "#"
    EMPTY = "."


class Platform:
    def __init__(self, filename: str) -> None:
        with open(filename, "r") as _f:
            self._platform_rows = [_.strip("\n") for _ in _f.readlines()]

        self._row_length = len(self._platform_rows[0])
        self._row_count = len(self._platform_rows)
        self._load = None
        self._starting_hash = hash(self)

    def _transpose(self) -> None:
        _transposed = []
        for row_index in range(len(self._platform_rows[0])):
            _transposed.append("".join([_[row_index] for _ in self._platform_rows]))
        self._platform_rows = _transposed

    def _mirror(self) -> None:
        _mirrored = []
        for row in self._platform_rows:
            _mirrored.append(row[::-1])
        self._platform_rows = _mirrored

    def __hash__(self) -> int:
        return hash("".join(self._platform_rows))

    @staticmethod
    def _tilt_row(row: str) -> str:
        _tilted_str = ""
        _empty_fields = 0
        _round_rocks = 0
        for position in row:
            match position:
                case ObjectType.CUBE_ROCK.value:
                    _tilted_str += (f"{ObjectType.ROUND_ROCK.value * _round_rocks}"
                                    f"{ObjectType.EMPTY.value * _empty_fields}"
                                    f"{ObjectType.CUBE_ROCK.value}")
                    _empty_fields = 0
                    _round_rocks = 0
                case ObjectType.ROUND_ROCK.value:
                    _round_rocks += 1
                case ObjectType.EMPTY.value:
                    _empty_fields += 1
        if row[-1] != ObjectType.CUBE_ROCK.value:
            _tilted_str += f"{ObjectType.ROUND_ROCK.value * _round_rocks}{ObjectType.EMPTY.value * _empty_fields}"
        return _tilted_str

    def _tilt_platform(self) -> None:
        _tilted_rows = []
        for row in self._platform_rows:
            _tilted_rows.append(self._tilt_row(row))
        self._platform_rows = _tilted_rows

    def tilt_north(self) -> None:
        self._transpose()
        self._tilt_platform()
        self._transpose()

    def tilt_west(self) -> None:
        # No rotations needed
        self._tilt_platform()

    def tilt_south(self) -> None:
        self._transpose()
        self._mirror()
        self._tilt_platform()
        self._mirror()
        self._transpose()

    def tilt_east(self) -> None:
        self._mirror()
        self._tilt_platform()
        self._mirror()

    @property
    def load(self) -> int:
        self._set_load()

        return self._load

    def _spin(self) -> None:
        self.tilt_north()
        self.tilt_west()
        self.tilt_south()
        self.tilt_east()

    def _set_load(self) -> None:
        _load = 0
        for row_index in range(self._row_count):
            _load += (self._row_count - row_index) * self._platform_rows[row_index].count(ObjectType.ROUND_ROCK.value)

        self._load = _load

    def spin_cycle(self, cycle_length: int) -> int:
        _hash = hash(self)
        _hashes = [self._starting_hash]
        _loads = []
        _done_cycles = 0

        while _hash not in _hashes and _done_cycles < cycle_length:
            _hashes.append(_hash)
            _loads.append(self.load)
            self._spin()
            _hash = hash(self)
            _done_cycles += 1

        if _done_cycles == cycle_length:
            return self.load

        _offset = _hashes.index(_hash)
        idempotence_cycle = len(_hashes) - _offset

        return _loads[(cycle_length - _offset) % idempotence_cycle + _offset]


def main(filename: str, cycles: int = 1000000000):
    platform = Platform(filename)
    platform.tilt_north()

    print(f"After tilting north the load is {platform.load}.")

    platform.tilt_west()
    platform.tilt_south()
    platform.tilt_east()

    load = platform.spin_cycle(cycles - 1)
    print(f"After {cycles} spin cycles the load is {load}.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
