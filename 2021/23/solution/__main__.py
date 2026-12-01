from solver import Solver
from state import State


def load_state(input_file: str) -> dict[str, list[str | None]]:
    with open(input_file, "r") as f:
        positions = [_.strip() for _ in f.readlines()]

    state: dict[str, list[str | None]] = {
        "H": [None] * 7,
    }

    positions = positions[2:-1]
    positions = [_.replace("#", "") for _ in positions]

    top, bottom = positions
    for position in range(len(top)):
        key = chr(ord("A") + position)
        state[key] = [top[position], bottom[position]]

    return state


def main(input_file: str) -> None:
    state = load_state(input_file)
    initial_state = State(state=state, energy=0)

    solver = Solver()
    final_state = solver.solve(initial_state)

    if final_state is None:
        print("No solution found!")
        return

    print(f"It takes {final_state.energy} units of energy to organize the amphipods.")

    unfolded_data = {
        "A": ["D", "D"],
        "B": ["C", "B"],
        "C": ["B", "A"],
        "D": ["A", "C"],
    }

    for home, insert in unfolded_data.items():
        initial_state.state[home] = [initial_state.state[home][0]] + insert + [initial_state.state[home][1]]

    unfolded_final_state = solver.solve(initial_state)
    if unfolded_final_state is None:
        print("No solution found!")
        return

    print(
        f"It takes {unfolded_final_state.energy} units of energy to organize the amphipods using the full input.",
        end="\n\n"
    )


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
