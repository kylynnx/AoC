def main(warmups: int) -> None:
    recipe_score = get_recipe_score(warmups)
    print(f"The score of the next recipes are {recipe_score}.")

    warmup = get_warmup_for_target_recipe(str(warmups))
    print(f"The scoreboard shows {warmup} recipes before our sequence.")


def update_recipes(recipes: list[int], elf_one: int, elf_two: int) -> tuple[list[int], int, int]:
    current_score = recipes[elf_one] + recipes[elf_two]
    recipes += [int(_) for _ in str(current_score)]

    elf_one = (recipes[elf_one] + 1 + elf_one) % len(recipes)
    elf_two = (recipes[elf_two] + 1 + elf_two) % len(recipes)

    return recipes, elf_one, elf_two


def  get_recipe_score(warmups: int) -> str:
    recipes = [3, 7]
    elf_one = 0
    elf_two = 1

    while len(recipes) < warmups + 10 + 1:
        recipes, elf_one, elf_two = update_recipes(recipes=recipes, elf_one=elf_one, elf_two=elf_two)

    return "".join(str(_) for _ in recipes[warmups: warmups + 10])


def get_warmup_for_target_recipe(target: str) -> int:
    recipes = [3, 7]
    target_digits = [int(_) for _ in str(target)]
    elf_one = 0
    elf_two = 1

    while recipes[-len(target):] != target_digits and recipes[-len(target) - 1: -1] != target_digits:
        recipes, elf_one, elf_two = update_recipes(recipes=recipes, elf_one=elf_one, elf_two=elf_two)

    return "".join(str(_) for _ in recipes).index(target)


if __name__ == "__main__":
    test_cases_forward = [
        (9, "5158916779"),
        (5, "0124515891"),
        (18, "9251071085"),
        (2018, "5941429882"),
    ]

    for test_warmups, expected_score in test_cases_forward:
        assert get_recipe_score(test_warmups) == expected_score


    test_cases_backward = [
        ("51589", 9),
        ("01245", 5),
        ("92510", 18),
        ("59414", 2018),
    ]
    for test_target, expected_warmup in test_cases_backward:
        assert get_warmup_for_target_recipe(test_target) == expected_warmup

    main(556061)
