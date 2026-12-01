import string
from itertools import combinations


def main(filename: str) -> None:
    with open(filename) as f:
        ids = [_.strip() for _ in f.readlines()]

    checksum = calculate_checksum(ids)
    print(f"The checksum is {checksum}.")

    common_letters = find_closest_ids(ids)
    print(f"The common letters between the two correct box IDs are '{common_letters}'.")


def calculate_checksum(ids: list[str]) -> int:
    letter_counts = [{_: idx.count(_) for _ in string.ascii_lowercase} for idx in ids]

    two_letter_count = 0
    three_letter_count = 0

    for word in letter_counts:
        if any(_ == 2 for _ in word.values()):
            two_letter_count += 1

        if any(_ == 3 for _ in word.values()):
            three_letter_count += 1

    return two_letter_count * three_letter_count


def find_closest_ids(ids: list[str]) -> str:
    similarity_scores = {(w1, w2): sum(a == b for a, b in zip(w1, w2)) for w1, w2 in combinations(ids, 2)}

    max_similarity = max(similarity_scores.values())
    maximally_similar_pair = [pair for pair, similarity in similarity_scores.items() if similarity == max_similarity][0]
    common_letters = "".join([a for a, b in zip(*maximally_similar_pair) if a == b])

    return common_letters


if __name__ == "__main__":
    main("input.txt")
