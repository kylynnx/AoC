from enum import Enum


class State(Enum):
    OCCUPIED = "#"
    EMPTY = "L"
    FLOOR = "."


class Ferry:
    def __init__(self, filename: str, tolerant: bool = False) -> None:
        with open(filename) as f:
            lines = [_.strip() for _ in f.readlines()]

        self._max_occupied_neighbors = 4 + int(tolerant)

        self._state = {}
        self._iterator = []
        self._dim_x = len(lines[0])
        self._dim_y = len(lines)
        self._directions = [1, -1, 1j, -1j, 1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j]

        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                position = x + y * 1j
                state = State(c)
                self._state[position] = state

        self._setup_iterator()

    def _setup_iterator(self) -> None:
        for position, state in self._state.items():
            if state == State.FLOOR:
                continue

            neighbors = []

            for direction in self._directions:
                neighbor = position + direction
                if (
                    0 <= neighbor.real < self._dim_x
                    and 0 <= neighbor.imag < self._dim_y
                    and self._state[neighbor] != State.FLOOR
                ):
                    neighbors.append(neighbor)

            self._iterator.append((position, neighbors))

    @property
    def occupied_seats(self) -> int:
        return sum(_ == State.OCCUPIED for _ in self._state.values())

    def evolve(self) -> None:
        changed = True
        while changed:
            changed = self._evolve_step()

    def _evolve_step(self) -> bool:
        new_state = {}
        changes = 0

        for position, neighbors in self._iterator:
            match self._state[position]:
                case State.OCCUPIED:
                    if sum(self._state[_] == State.OCCUPIED for _ in neighbors) >= self._max_occupied_neighbors:
                        new_state[position] = State.EMPTY
                        changes += 1
                    else:
                        new_state[position] = State.OCCUPIED
                case State.EMPTY:
                    if all(self._state[_] != State.OCCUPIED for _ in neighbors):
                        new_state[position] = State.OCCUPIED
                        changes += 1
                    else:
                        new_state[position] = State.EMPTY
                case _:
                    continue

        self._state = new_state

        return changes > 0


class LineOfSightFerry(Ferry):
    def _setup_iterator(self) -> None:
        for position, state in self._state.items():
            if state == State.FLOOR:
                continue

            neighbors = []

            for direction in self._directions:
                neighbor = position + direction
                while 0 <= neighbor.real < self._dim_x and 0 <= neighbor.imag < self._dim_y:
                    if self._state[neighbor] != State.FLOOR:
                        neighbors.append(neighbor)
                        break
                    neighbor += direction

            self._iterator.append((position, neighbors))


def main(filename: str) -> None:
    ferry = Ferry(filename)
    ferry.evolve()
    print(f"When the ferry settles there are {ferry.occupied_seats} occupied seats.")

    line_of_sight_ferry = LineOfSightFerry(filename, tolerant=True)
    line_of_sight_ferry.evolve()
    print(f"With the more tolerant passengers {line_of_sight_ferry.occupied_seats} are occupied.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
