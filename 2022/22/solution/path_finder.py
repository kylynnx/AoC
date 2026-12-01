from monkey_map import MonkeyMap
from monkey_path import MonkeyPath


class PathFinder:
    def __init__(self, monkey_path: MonkeyPath, monkey_map: MonkeyMap, starting_direction: complex = 1) -> None:
        self._direction = starting_direction
        self._position = monkey_map.starting_position
        self._path = monkey_path
        self._map = monkey_map

    @property
    def password(self) -> int:
        row = self._position.imag
        column = self._position.real

        match self._direction:
            case 1:
                direction_value = 0
            case -1:
                direction_value = 2
            case 1j:
                direction_value = 1
            case _:  # -1j
                direction_value = 3

        return int(1000 * row + 4 * column + direction_value)

    def walk(self) -> None:
        for steps, turn in self._path:
            for _ in range(steps):
                self._position, walking = self._map.walk(position=self._position, direction=self._direction)

                if not walking:
                    break

            self._direction *= turn
