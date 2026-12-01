from rock import Rock, Coordinate


class GasJet:
    def __init__(self, gas_jet_pattern: str) -> None:
        self._pattern = gas_jet_pattern
        self._current_index = 0
        self._pattern_length = len(gas_jet_pattern)

    @property
    def index(self) -> int:
        return self._current_index

    def push(self, rock: Rock) -> list[Coordinate]:
        direction = 1 if self._pattern[self._current_index] == '>' else -1
        self._current_index = (self._current_index + 1) % self._pattern_length

        return [Coordinate(r.x + direction, r.y) for r in rock]

    def reset(self) -> None:
        self._current_index = 0
