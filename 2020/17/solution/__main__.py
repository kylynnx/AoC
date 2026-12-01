from game import Game


def main(filename: str, rounds: int = 6) -> None:
    simulate(filename, dimension=3, rounds=rounds)
    simulate(filename, dimension=4, rounds=rounds)


def simulate(filename: str, dimension: int, rounds: int) -> None:
    game = Game(
        initial_state_file=filename,
        dimension=dimension,
        neighbors_to_stay_active={2, 3},
        neighbors_to_become_active={3},
    )

    game.run(rounds=rounds)
    print(f"After {rounds} rounds in {dimension}D a total of {game.active_units} units are active.")


if __name__ == "__main__":
    main(filename="../test.txt")
    main(filename="../input.txt")
