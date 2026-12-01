from num2words import num2words


def main(starting_numbers: list[int]) -> None:
    result = play_memory_game(starting_numbers=starting_numbers, rounds=2020)
    print(f"The 2020th number is {result}.")

    huge=30000000
    result = play_memory_game(starting_numbers=starting_numbers, rounds=huge)
    print(f"After {num2words(huge)} turns, the last spoken number is {result}.")


def play_memory_game(starting_numbers: list[int], rounds: int) -> int:
    last_occurrence = {_: idx + 1 for idx, _ in enumerate(starting_numbers)}
    second_to_last_occurrence = {_: 0 for _ in starting_numbers}
    turn = len(starting_numbers) + 1
    last = starting_numbers[-1]

    while turn <= rounds:
        if second_to_last_occurrence[last] == 0:
            last = 0
            second_to_last_occurrence[last] = last_occurrence[last]
            last_occurrence[last] = turn
        else:
            last = last_occurrence[last] - second_to_last_occurrence[last]
            if last not in last_occurrence:
                second_to_last_occurrence[last] = 0
                last_occurrence[last] = turn
            else:
                second_to_last_occurrence[last] = last_occurrence[last]
                last_occurrence[last] = turn
        turn += 1

    return last


if __name__ == "__main__":
    main([0, 3, 6])
    main([19, 0, 5, 1, 10, 13])
