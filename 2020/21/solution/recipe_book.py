from collections import defaultdict

from allergen_map import AllergenMap


class RecipeBook:
    def __init__(self) -> None:
        self._ingredients = set()
        self._ingredient_count: dict[str, int] = defaultdict(int)
        self._allergen_map = AllergenMap()

    @property
    def canonical_dangerous_ingredient_list(self) -> str:
        return self._allergen_map.canonical_dangerous_ingredient_list

    def add_recipe(self, ingredients: list[str], allergens: set[str]) -> None:
        self._ingredients.update(ingredients)

        for allergen in allergens:
            self._allergen_map.add_allergen(allergen=allergen, ingredients=ingredients)

        for ingredient in ingredients:
            self._ingredient_count[ingredient] += 1

    def count_allergen_free_ingredients(self) -> int:
        allergen_free_ingredients = self._ingredients.difference(self._allergen_map.ingredients)

        return sum(self._ingredient_count[ingredient] for ingredient in allergen_free_ingredients)
