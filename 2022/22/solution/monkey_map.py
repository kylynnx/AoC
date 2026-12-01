class MonkeyMap:
    def __init__(self, map_string: str) -> None:
        lines = [_ for _ in map_string.split("\n")]

        self._map = {}

        for y, line in enumerate(lines):
            for x, position in enumerate(line):
                if position == " ":
                    continue

                self._map[x + 1 + (y + 1) * 1j] = position == "."

    @property
    def starting_position(self) -> complex:
        real = min(_.real for _ in self._map if _.imag == 1)
        return real + 1j

    def walk(self, position: complex, direction: complex) -> tuple[complex, bool]:
        new_position = position + direction

        if new_position not in self._map:
            match direction:
                case 1:
                    new_real = min(_.real for _ in self._map if _.imag == position.imag)
                    new_position = new_real + 1j * position.imag
                case -1:
                    new_real = max(_.real for _ in self._map if _.imag == position.imag)
                    new_position = new_real + 1j * position.imag
                case 1j:
                    new_imag = min(_.imag for _ in self._map if _.real == position.real)
                    new_position = position.real + 1j * new_imag
                case _:  # -1j
                    new_imag = max(_.imag for _ in self._map if _.real == position.real)
                    new_position = position.real + 1j * new_imag

        if not self._map[new_position]:
            return position, False

        return new_position, True
