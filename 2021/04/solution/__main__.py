from bingo_board import BingoBoard


def main(filename: str) -> None:
    with open(filename) as f:
        numbers, *boards = f.read().split("\n\n")

    numbers = [int(_) for _ in numbers.split(",")]
    boards = [BingoBoard(idx = idx + 1, board=_, numbers=numbers) for idx, _ in enumerate(boards)]

    first_winner = max(boards, key=lambda b: -1 * len(b))
    print(first_winner)

    last_winner = max(boards, key=lambda b: len(b))
    print(last_winner)


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
