from game import Game
from recursive_game import RecursiveGame


def read_decks(input_file: str) -> tuple[list[int], list[int]]:
    with open(input_file, "r") as f:
        content = f.read()

    one, two = [[int(_) for _ in player.split(":\n")[1].split("\n")] for player in  content.split("\n\n")]

    return one, two


def determine_score(deck: list[int]) -> int:
    return sum(card * factor for card, factor in zip(deck, range(len(deck), 0, -1)))


def main(input_file: str) -> None:
    one, two = read_decks(input_file)
    game = Game(one=list(one), two=list(two))
    score = determine_score(game.winning_deck)
    print(f"The winner's score is {score}.")

    recursive_game = RecursiveGame(one=one, two=two)
    recursive_score = determine_score(recursive_game.winning_deck)
    print(f"In the recursive game the winning score is {recursive_score}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
