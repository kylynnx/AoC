from recipe_book import RecipeBook


def read_recipes(input_file: str) -> RecipeBook:
    with open(input_file, "r") as f:
        recipes = [_.strip() for _ in f.readlines()]

    recipe_book = RecipeBook()

    for recipe in recipes:
        ingredients, allergens = recipe.split(" (")

        ingredients = list(ingredients.split(" "))
        allergens = set(allergens.strip(")")[9:].split(", "))

        recipe_book.add_recipe(ingredients=ingredients, allergens=allergens)

    return recipe_book


def main(input_file: str) -> None:
    recipe_book = read_recipes(input_file)
    safe_ingredient_count = recipe_book.count_allergen_free_ingredients()
    print(f"The safe ingredients appear {safe_ingredient_count} times.")

    canonical_dangerous_ingredient_list = recipe_book.canonical_dangerous_ingredient_list
    print(f"The cannonical dangerous ingredient_list is {canonical_dangerous_ingredient_list}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
