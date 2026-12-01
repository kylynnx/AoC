class AllergenMap:
    def __init__(self) -> None:
        self._map: dict[str, set[str]] = dict()
        self._is_solved = False
        self._canonical_dangerous_ingredient_list = None
        self._solution: dict[str, str] = dict()

    @property
    def allergens(self) -> set[str]:
        return set(self._map.keys())

    @property
    def ingredients(self) -> set[str]:
        return set().union(*self._map.values())

    @property
    def canonical_dangerous_ingredient_list(self) -> str:
        if not self._is_solved:
            self._solve()

        if self._canonical_dangerous_ingredient_list is None:
            alphabetically_sorted_ingredients = sorted(
                [(allergen, ingredients) for allergen, ingredients in self._solution.items()],
                key=lambda x: x[0]
            )

            self._canonical_dangerous_ingredient_list = ",".join(i for _, i in alphabetically_sorted_ingredients)

        return self._canonical_dangerous_ingredient_list

    def add_allergen(self, allergen: str, ingredients: list[str]) -> None:
        self._is_solved = False
        if allergen not in self._map:
            self._map[allergen] = set(ingredients)
        else:
            self._map[allergen].intersection_update(ingredients)

    def _solve(self) -> None:
        self._canonical_dangerous_ingredient_list = None

        copy_map = {
            allergen: ingredients.copy() for allergen, ingredients in self._map.items()
            if allergen not in self._solution
        }

        self._solution = {
            allergen: ingredients.pop() for allergen, ingredients in copy_map.items() if len(ingredients) == 1
        }

        while unsolved_allergens := [_ for _ in self._map if _ not in self._solution]:
            for allergen in unsolved_allergens:
                copy_map[allergen].difference_update(set(self._solution.values()))
            self._solution.update(
                {allergen: ingredients.pop() for allergen, ingredients in copy_map.items() if len(ingredients) == 1}
            )

        self._is_solved = True
