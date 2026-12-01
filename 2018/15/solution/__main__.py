from battle import Battle
from elf_death_exception import ElfDeathException
from team import Team


def main(filename: str) -> None:
    battle = Battle(filename)
    battle.fight()
    print(
        f"The outcome of this battle is {battle.outcome} after {battle.rounds} rounds. Team {battle.winner.name} wins."
    )

    attack_power, no_losses_outcome = find_minimal_attack_power(filename)
    print(
        f"The elves need power {attack_power} to suffer no losses. The outcome of that combat is {no_losses_outcome}."
    )


def find_minimal_attack_power(filename: str) -> tuple[int, int]:
    attack_power = 3
    suffering_losses = True

    while suffering_losses:
        attack_power += 1

        try:
            battle = Battle(filename, elf_power=attack_power, raise_on_elf_death=True)
            battle.fight()
            return attack_power, battle.outcome

        except ElfDeathException:
            continue

    return -1, -1


if __name__ == "__main__":
    test_cases = [
        ("../tests/test_0.txt", 47, 590, 27730, Team.GOBLIN),
        ("../tests/test_1.txt", 37, 982, 36334, Team.ELF),
        ("../tests/test_2.txt", 46, 859, 39514, Team.ELF),
        ("../tests/test_3.txt", 35, 793, 27755, Team.GOBLIN),
        ("../tests/test_4.txt", 54, 536, 28944, Team.GOBLIN),
        ("../tests/test_5.txt", 20, 937, 18740, Team.GOBLIN),
    ]

    for test_file, expected_rounds, expected_hp, expected_outcome, expected_team in test_cases:
        test_battle = Battle(test_file)

        test_battle.fight()

        assert test_battle.rounds == expected_rounds
        assert test_battle.final_hit_points == expected_hp
        assert test_battle.outcome == expected_outcome
        assert test_battle.winner == expected_team

    min_attack_test_cases = [
        ("../tests/test_0.txt", (15, 4988)),
        ("../tests/test_1.txt", (4, 29064)),
        ("../tests/test_2.txt", (4, 31284)),
        ("../tests/test_3.txt", (15, 3478)),
        ("../tests/test_4.txt", (12, 6474)),
        ("../tests/test_5.txt", (34, 1140)),
    ]

    for test_file, expected_result in min_attack_test_cases:
        assert find_minimal_attack_power(filename=test_file) == expected_result

    main("../input.txt")
