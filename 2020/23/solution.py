def main(starting_labels: str) -> None:
    cups = [int(_) for _ in starting_labels]

    result = play(cups=cups, moves=100)

    current = result[1]
    labels = ""

    while current != 1:
        labels += str(current)
        current = result[current]

    print(f"After {100} moves the labels read '{labels}'.")

    cups += list(range(max(cups) + 1, 1000000 + 1))
    result = play(cups=cups, moves=10000000)
    first = result[1]
    second = result[first]
    print(f"The cups after '1' are labeled '{first}' and '{second}' giving the result '{first * second}'")


def play(cups: list[int], moves: int) -> dict[int, int]:
    successors = dict(zip(cups, cups[1:] + [cups[0]]))
    current = cups[0]

    for _ in range(moves):
        current = move(successors, current=current)

    return successors


def move(successors: dict[int, int], current: int) -> int:
    first = successors[current]
    second = successors[first]
    third = successors[second]
    after_picked_up = successors[third]

    destination = current - 1

    while destination in (first, second, third) or destination == 0:
        if destination == 0:
            destination = len(successors)
        else:
            destination -= 1

    successors[current] = after_picked_up
    successors[third] = successors[destination]
    successors[destination] = first

    return after_picked_up


if __name__ == "__main__":
    main(starting_labels="389125467")

    with open("input.txt", "r") as f:
        main(starting_labels=f.read())
