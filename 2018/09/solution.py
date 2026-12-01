from collections import defaultdict, deque


def main(players: int, last_marble: int) -> None:
    highscore = calculate_highscore(players=players, last_marble=last_marble)
    print(f"The highscore is {highscore}.")

    highscore = calculate_highscore(players=players, last_marble=last_marble * 100)
    print(f"With 100x larger last marble score the highscore is {highscore}.")


def calculate_highscore(players: int, last_marble: int) -> int:
    scores = defaultdict(int)
    marbles = deque([0])

    for marble in range(1, last_marble + 1):
        if marble % 23 == 0:
            marbles.rotate(7)
            scores[marble % players] += marble + marbles.pop()
            marbles.rotate(-1)
            last_added_score = marble
        else:
            marbles.rotate(-1)
            marbles.append(marble)

    return max(scores.values())


if __name__ == "__main__":
    test_cases = [
        (9, 25, 32),
        (10, 1618, 8317),
        (13, 7999, 146373),
        (17, 1104, 2764),
        (21, 6111, 54718),
        (30, 5807, 37305),
    ]

    for n_players, max_marble, expected_score in test_cases:
        assert calculate_highscore(players=n_players, last_marble=max_marble) == expected_score

    main(players=478, last_marble=71240)
