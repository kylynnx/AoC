class DumboOctopus:
    def __init__(self, energy_level: int) -> None:
        self._energy_level = energy_level
        self._flashes = 0
        self._has_flashed = False

    @property
    def energy_level(self) -> int:
        return self._energy_level

    @property
    def flashes(self) -> int:
        return self._flashes

    def induce(self) -> int:
        if not self._has_flashed:
            self._energy_level += 1

        return self._energy_level

    def flash(self) -> None:
        if self._has_flashed:
            raise ValueError()

        self._has_flashed = True

        self._flashes += 1
        self._energy_level = 0

    def reset(self) -> None:
        self._has_flashed = False
