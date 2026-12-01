determine_play_scoring = {
    "A X": 4,
    "A Y": 8,
    "A Z": 3,

    "B X": 1,
    "B Y": 5,
    "B Z": 9,

    "C X": 7,
    "C Y": 2,
    "C Z": 6
}


determine_winner_scoring = {
    "A X": 3,
    "A Y": 4,
    "A Z": 8,

    "B X": 1,
    "B Y": 5,
    "B Z": 9,

    "C X": 2,
    "C Y": 6,
    "C Z": 7
}


def apply_strategy(strategy: list[str], scoring: dict[str, int]) -> int:
    return sum(scoring[_] for _ in strategy)


def main(filename: str) -> None:
    with open(filename, "r") as f:
        strategy = [_.strip("\n") for _ in f.readlines()]

    score = apply_strategy(strategy, determine_play_scoring)
    print(f"Using the strategy guide to determine my play gives a score of {score} points.")

    score = apply_strategy(strategy, determine_winner_scoring)
    print(f"Using it to determine who should win the round ends with a score of {score} points.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
