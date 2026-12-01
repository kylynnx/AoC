from itertools import combinations


def read_input(filename: str) -> list[int]:
    with open(filename) as f:
        return [int(_) for _ in f.readlines()]


def count_combinations(volume: int, containers: list[int], use_minimal_combinations: bool = False) -> int:
    container_count = len(containers)
    combination_count = 0
    found_minimal = False

    for n_containers in range(2, container_count + 1):
        if found_minimal and use_minimal_combinations:
            break

        for selected_containers in combinations(containers, n_containers):
            if sum (_ for _ in selected_containers) == volume:
                found_minimal = True
                combination_count += 1

    return combination_count


def main(filename: str, volume: int) -> None:
    containers = read_input(filename)
    combination_count = count_combinations(containers=containers, volume=volume)
    print(f"In total there are {combination_count} combinations of containers to fit the {volume}L of eggnog.")

    minimal_combination_count = count_combinations(containers=containers, volume=volume, use_minimal_combinations=True)
    print(f"{minimal_combination_count} of these use the minimal amount of containers.")


if __name__ == "__main__":
    main("test.txt", 25)
    main("input.txt", volume=150)
