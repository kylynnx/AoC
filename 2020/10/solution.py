def main(filename: str) -> None:
    with open(filename) as f:
        ratings = [int(_) for _ in f.readlines()]

    ratings += [0, max(ratings) + 3]
    ratings.sort()

    rating_difference_counts = get_rating_difference_counts(ratings)
    difference_one = rating_difference_counts[1]
    difference_three = rating_difference_counts[3]
    print(
        f"In this configuration a 1-jolt difference appears {difference_one} times and a 3-jolt difference "
        f"{difference_three} times. Resulting in a product of {difference_one * difference_three}."
    )

    arrangements = count_arrangements(ratings)
    print(f"The adapters can be arranged in {arrangements} distinct ways.")


def get_rating_difference_counts(ratings: list[int]) -> dict[int, int]:
    differences = [large - small for small, large in zip(ratings[:-1], ratings[1:])]
    difference_count = {_: differences.count(_) for _ in set(differences)}
    return difference_count


def count_arrangements(ratings: list[int]) -> int:
    ways_to_rating = {0: 1}

    idx = 1
    while idx < len(ratings):
        rating = ratings[idx]
        lower_ratings_in_range = [_ for _ in ratings[:idx] if rating - _ <= 3]
        ways_to_rating[rating] = sum(ways_to_rating[_] for _ in lower_ratings_in_range)
        idx += 1

    return ways_to_rating[ratings[-1]]


if __name__ == "__main__":
    main("test_small.txt")
    main("test_large.txt")
    main("input.txt")
