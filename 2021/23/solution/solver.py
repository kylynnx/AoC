from copy import deepcopy
from heapq import heappush, heappop

from state import State
from utility import Amphipod, Energies, Waypoints, Steps


class Solver:
    def solve(self, initial_state: State) -> State | None:
        queue: list[tuple[int, State]] = []
        heappush(queue, (0, initial_state))
        seen_states: set[int] = set()

        while queue:
            _, current_state = heappop(queue)

            if hash(current_state) in seen_states:
                continue

            if all(all(_ == amphipod.value for _ in current_state.state[amphipod.value]) for amphipod in Amphipod):
                return current_state

            seen_states.add(hash(current_state))
            next_states = self.get_valid_moves(current_state)

            for next_state in next_states:
                heappush(queue, (next_state.energy, next_state))

        return None

    @staticmethod
    def get_valid_moves(state: State) -> list[State]:
        for hallway_position in range(7):
            amphipod = state.state["H"][hallway_position]
            if amphipod is None or not state.home_open(amphipod):
                continue

            if any(state.state["H"][_] is not None for _ in Waypoints.data[hallway_position][amphipod]):
                continue

            home_position = state.first_empty_position_in_home(amphipod)

            steps = Steps.data[hallway_position][amphipod] + home_position

            new_energy = state.energy + steps * Energies.data[amphipod]

            new_state = deepcopy(state.state)
            new_state["H"][hallway_position] = None
            new_state[amphipod][home_position] = amphipod

            return [State(state=new_state, energy=new_energy, steps=state.steps + 1)]

        moves = []

        for home in Amphipod:
            if state.home_open(home.value):
                continue

            position, amphipod = state.top_amphipod_in_home(home.value)

            if position is None or amphipod is None:
                continue

            for hallway_position in range(7):
                if (state.state["H"][hallway_position] is not None
                    or any(state.state["H"][_] is not None for _ in Waypoints.data[hallway_position][home.value])):
                    continue

                steps = Steps.data[hallway_position][home.value] + position

                new_energy = state.energy + steps * Energies.data[amphipod]
                new_state = deepcopy(state.state)
                new_state["H"][hallway_position] = amphipod
                new_state[home.value][position] = None

                moves.append(State(state=new_state, energy=new_energy, steps=state.steps + 1))

        return moves
