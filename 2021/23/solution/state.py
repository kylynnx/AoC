class State:
    def __init__(self, state: dict[str, list[str | None]], energy: int = 0, steps: int = 0) -> None:
        self._state = state
        self._energy = energy
        self._steps = steps

    def __hash__(self) -> int:
        return hash(tuple(tuple(value) for _, value in sorted(self._state.items())))

    @property
    def energy(self) -> int:
        return self._energy

    @property
    def state(self) -> dict[str, list[str | None]]:
        return self._state

    @property
    def steps(self) -> int:
        return self._steps

    def __lt__(self, other) -> bool:
        return self._energy < other.energy

    def home_open(self, amphipod: str) -> bool:
        return all(_ in (None, amphipod) for _ in self._state[amphipod])

    def first_empty_position_in_home(self, amphipod: str) -> int:
        return len(self.state[amphipod]) - 1 -self._state[amphipod][::-1].index(None)

    def top_amphipod_in_home(self, home: str) -> tuple[int | None, str | None]:
        for position in range(len(self._state[home])):
            amphipod = self._state[home][position]

            if amphipod is not None:
                return position, amphipod

        return None, None
