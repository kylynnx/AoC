from math import prod


def main(filename: str) -> None:
    with open(filename) as f:
        identifiers = [int(_.strip()) for _ in f.readlines()]


    unique_identifiers = set(identifiers)
    identifiers = sorted(((identifiers.count(_), _) for _ in unique_identifiers), reverse=True)
    product = prod(_id for _, _id in identifiers[:3])
    print(f"The product of the three most common IDs is {product}.")

    product = prod(_id for _, _id in identifiers[-3:])
    print(f"The product of the three least common IDs is {product}.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
