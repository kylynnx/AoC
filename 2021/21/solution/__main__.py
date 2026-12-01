from functools import lru_cache
from itertools import product

from num2words import num2words

from deterministic_die import DeterministicDie


dirac_die_outcomes = [sum(_) for _ in product(range(1, 3 + 1), repeat=3)]


def play_deterministic(position_one: int, position_two: int, positions: int = 10, winning_score: int = 1000) -> tuple[int, int, int, int]:
    die = DeterministicDie(sides=100)
    score_one = 0
    score_two = 0
    turns = 0

    while True:
        steps = next(die)
        position_one = (position_one + steps) % positions
        if position_one == 0:
            position_one += positions

        score_one += position_one
        turns += 1

        if score_one >= winning_score:
            return 1, score_two, turns, die.roll_count

        steps = next(die)
        position_two = (position_two + steps) % positions
        if position_two == 0:
            position_two += positions

        score_two += position_two
        turns += 1

        if score_two >= winning_score:
            return 2, score_one, turns, die.roll_count


@lru_cache(maxsize=None)
def play_quantum(pos_one: int, score_one: int, pos_two: int, score_two: int) -> tuple[int, int]:
    one_wins = 0
    two_wins = 0

    for outcome in dirac_die_outcomes:
        new_pos_one = (pos_one + outcome) % 10
        if new_pos_one == 0:
            new_pos_one += 10
        new_score_one = score_one + new_pos_one

        if new_score_one >= 21:
            one_wins += 1
        else:
            sub_two, sub_one = play_quantum(
                pos_one=pos_two, score_one=score_two, pos_two=new_pos_one, score_two=new_score_one
            )
            one_wins += sub_one
            two_wins += sub_two

    return one_wins, two_wins


def main(input_file: str) -> None:
    with open(input_file) as f:
        lines = [_.strip() for _ in f.readlines()]

    starting_positions = [int(line.split(" ")[-1]) for line in lines]

    winning_player, losing_score, turns, rolls = play_deterministic(*starting_positions)

    print(f"After {turns} player {winning_player} wins")
    print(f"At this point the die has been rolled {rolls} times.")
    print(f"The losing player scored {losing_score}.")
    print(f"This puts the result at {losing_score * rolls}.", end="\n\n")

    one_wins, two_wins = play_quantum(
        pos_one=starting_positions[0], score_one=0, pos_two=starting_positions[1], score_two=0
    )

    print(f"Playing with the quantum die leads to a total of {num2words(one_wins + two_wins)} games.")
    print(f"Player 1 wins {one_wins} times, while player 2 wins {two_wins} times.")
    print(f"The higher win number is {max(one_wins, two_wins)}.", end="\n\n")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
