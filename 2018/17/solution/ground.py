import re
from collections import defaultdict, deque

from point import Point
from water_state import WaterState, State, StateDict


class Ground:
    def __init__(self, scans: list[str], source_location: Point = Point(x=500, y=0)) -> None:
        self._source_location = source_location
        self._ground_is_clay_at = defaultdict(bool)
        self._water_state_at = StateDict()

        for scan in scans:
            self._read_scan(scan=scan)

        self._min_y = min(y for _, y in self._ground_is_clay_at)
        self._max_y = max(y for _, y in self._ground_is_clay_at) + 1

    def __repr__(self) -> str:
        min_x = min(min(_.x for _ in self._water_state_at), min(_.x for _ in self._ground_is_clay_at))
        max_x = max(max(_.x for _ in self._water_state_at), max(_.x for _ in self._ground_is_clay_at))

        min_y = min(min(_.y for _ in self._water_state_at), min(_.y for _ in self._ground_is_clay_at)) + 1
        max_y = max(max(_.y for _ in self._water_state_at), max(_.y for _ in self._ground_is_clay_at))
        representation = "".join("+" if x == 500 else "." for x in range(min_x, max_x + 1)) + "\n"

        for y in range(min_y, max_y + 1):
            row = ""
            for x in range(min_x, max_x + 1):
                if self._ground_is_clay_at[Point(x=x, y=y)]:
                    row += WaterState.CLAY.value
                else:
                    row += self._water_state_at[Point(x=x, y=y)].state.value
            representation += row + "\n"

        return representation

    @property
    def reachable_positions(self) -> int:
        return len([_ for _ in self._water_state_at.values() if _.state in (WaterState.FLOWING, WaterState.RESTING)])

    def _read_scan(self, scan: str) -> None:
        if scan.startswith("x"):
            self._read_line_scan(scan=scan, fixed_name="x", variable_name="y")
            return

        self._read_line_scan(scan=scan, fixed_name="y", variable_name="x")

    def _read_line_scan(self, fixed_name: str, variable_name: str, scan: str) -> None:
        re_match = re.match(fr"^{fixed_name}=([0-9]+), {variable_name}=([0-9]+)\.\.([0-9]+)$", scan)

        if re_match is None:
            raise ValueError(f"Invalid scan format: {scan}")

        fixed = int(re_match.group(1))
        min_variable = int(re_match.group(2))
        max_variable = int(re_match.group(3)) + 1

        for variable in range(min_variable, max_variable):
            point = Point(**{fixed_name: fixed, variable_name: variable})
            self._ground_is_clay_at[point] = True

    def simulate_flow(self) -> None:
        start_position = self._source_location + Point(x=0, y=1)
        start = State(position=start_position, state=WaterState.FLOWING)
        path = deque([start])
        self._water_state_at[start.position] = start
        finished_positions = set()

        while path:
            state = path[0]
            start_state = state.state
            start_left = state.left
            start_right = state.right

            next_steps, remove_state = self._evaluate_tile(state=state)
            self._water_state_at[state.position + Point(x=0, y=-1)].bottom = state.state

            if remove_state:
                previous_step = path.popleft()
                finished_positions.add((previous_step.position, start_state, start_left, start_right))

            for step in next_steps:
                if (step.position, step.state, step.left, step.right) in finished_positions:
                    continue

                path.appendleft(step)

    def _evaluate_tile(self, state: State) -> tuple[list[State], bool]:
        if state.bottom is None:
            down = state.position + Point(x=0, y=+1)

            if down.y >= self._max_y:
                state.bottom = WaterState.FLOWING
                self._water_state_at[down] = State(position=down, state=WaterState.FLOWING_OUT_OF_BOUND)
                return [], True

            if self._ground_is_clay_at[down]:
                state.bottom = WaterState.CLAY
                new_states = self._evaluate_horizontal(state=state)

                if all(_ in (WaterState.RESTING, WaterState.CLAY) for _ in (state.left, state.right, state.bottom)):
                    state.state = WaterState.RESTING

                return new_states, True

            if (
                down in self._water_state_at
                and self._water_state_at[down].state == WaterState.FLOWING
            ):
                state.bottom = self._water_state_at[down].state
                return [], True

            else:
                new_state = State(position=down, state=WaterState.FLOWING)
                state.bottom = WaterState.FLOWING
                self._water_state_at[down] = new_state
                return [new_state], False

        else:
            if state.bottom in (WaterState.FLOWING, WaterState.FLOWING_OUT_OF_BOUND):
                return [], True

            new_states = self._evaluate_horizontal(state=state)
            top_state = self._water_state_at[state.position + Point(x=0, y=-1)].state
            bound = (
                top_state != WaterState.FLOWING
                and state.bottom in (WaterState.RESTING, WaterState.CLAY)
                and (
                    state.left in (WaterState.RESTING, WaterState.CLAY)
                    or state.right in (WaterState.RESTING, WaterState.CLAY)
                )
            )

            if bound:
                if state.left == WaterState.FLOWING:
                    new_states.append(self._water_state_at[state.position + Point(x=-1, y=0)])
                if state.right == WaterState.FLOWING:
                    new_states.append(self._water_state_at[state.position + Point(x=1, y=0)])

            bound = bound or all(_ in (WaterState.RESTING, WaterState.CLAY) for _ in (state.left, state.right, state.bottom))

            if bound:
                state.state = WaterState.RESTING
                return new_states, True

            return new_states, True

    def _evaluate_horizontal(self, state: State) -> list[State]:
        new_states = []

        left = self._evaluate_direction(state=state, direction=Point(x=-1, y=0), forward="left", backward="right")
        if left.state == WaterState.FLOWING:
            new_states.append(left)
        state.left = left.state

        right = self._evaluate_direction(state=state, direction=Point(x=1, y=0), forward="right", backward="left")
        if right.state == WaterState.FLOWING:
            new_states.append(right)
        state.right = right.state

        return new_states

    def _evaluate_direction(self, state: State, direction: Point, forward: str, backward: str) -> State:
        states = []
        previous_state = state
        flowing = True

        while flowing:
            position = previous_state.position + direction
            new_state = self._water_state_at[position]

            if self._ground_is_clay_at[position]:
                new_state.state = WaterState.CLAY
                setattr(previous_state, forward, WaterState.CLAY)
                states.append(new_state)
                flowing = False
            elif new_state.state == WaterState.FLOWING:
                setattr(previous_state, forward, WaterState.FLOWING)
                setattr(new_state, backward, WaterState.FLOWING)
                states.append(new_state)
                flowing = False
            else:
                new_state.state = WaterState.FLOWING
                states.append(new_state)
                setattr(previous_state, forward, WaterState.FLOWING)
                setattr(new_state, backward, WaterState.FLOWING)

                down = position + Point(x=0, y=1)
                if not self._ground_is_clay_at[down] and self._water_state_at[down].state == WaterState.SAND:
                    flowing = False
                else:
                    new_state.bottom = self._water_state_at[down].state

            previous_state = new_state

        if states[-1].state == WaterState.CLAY and len(states) > 1:
            states[-2].state = WaterState.RESTING
            previous_state = states[-2]

            for new_state in states[:-2]:
                new_state.state = WaterState.RESTING
                setattr(new_state, forward, WaterState.RESTING)
                setattr(previous_state, backward, WaterState.RESTING)
                previous_state = new_state

            setattr(state, forward, states[-2].state)
            return states[-2]

        return states[-1]

    def visualize(self) -> None:
        print(repr(self))
