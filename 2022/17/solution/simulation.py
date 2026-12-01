from rock import Rock, Coordinate
from gas_jet import GasJet
from rock import RockIterator


def can_move(rock: Rock, settled_rocks: set[Coordinate]) -> bool:
    return not any(r.x == 5 or r.x == -3 or r.y == 0 or r in settled_rocks for r in rock)


def simulate(rocks: RockIterator, gas_jet: GasJet, max_rocks: int) -> int:
    simulated_rocks = 0
    settled_rocks = set()

    max_height = 0

    seen_states = set()
    state_lookup = {}
    column_peaks = [0] * 7

    searching = True
    additional_height = 0

    while simulated_rocks < max_rocks:
        if searching:
            gas_jet_index = gas_jet.index
            rock_index = rocks.index
            relative_heights = tuple(max_height - _ for _ in column_peaks)

            state = (gas_jet_index, rock_index, relative_heights)

            if state in seen_states:
                previous_step, previous_height = state_lookup[state]
                height_difference = max_height - previous_height
                steps = simulated_rocks - previous_step

                cycles = (max_rocks - simulated_rocks) // steps
                additional_height = cycles * height_difference
                simulated_rocks += cycles * steps
                searching = False
            else:
                seen_states.add(state)
                state_lookup[state] = (simulated_rocks, max_height)

        rock = [Coordinate(r.x, r.y + max_height + 4) for r in next(rocks)]
        simulated_rocks += 1

        falling = True

        while falling:
            pushed_rock = gas_jet.push(rock)

            if can_move(pushed_rock, settled_rocks):
                rock = pushed_rock

            fallen_rock = [Coordinate(r.x, r.y - 1) for r in rock]

            falling = can_move(fallen_rock, settled_rocks)

            if falling:
                rock = fallen_rock

        settled_rocks.update(rock)
        max_height = max(max_height, max(r.y for r in rock))
        if searching:
            for piece in rock:
                column_peaks[piece.x + 2] = max(column_peaks[piece.x + 2], piece.y)

    return max_height + additional_height


