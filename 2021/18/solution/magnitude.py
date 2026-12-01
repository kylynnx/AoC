def calculate_magnitude(snailfish_number: str | list | int) -> int:
    if isinstance(snailfish_number, str):
        snailfish_number = eval(snailfish_number)

    if isinstance(snailfish_number, int):
        return snailfish_number

    left, right = snailfish_number

    return 3 * calculate_magnitude(left) + 2 * calculate_magnitude(right)


if __name__ == "__main__":
    magnitude_test_cases = [
        ("[9,1]", 29),
        ("[[9,1],[1,9]]", 129),
        ("[[1,2],[[3,4],5]]", 143),
        ("[[[[0,7],4],[[7,8],[6,0]]],[8,1]]", 1384),
        ("[[[[1,1],[2,2]],[3,3]],[4,4]]", 445),
        ("[[[[3,0],[5,3]],[4,4]],[5,5]]", 791),
        ("[[[[5,0],[7,4]],[5,5]],[6,6]]", 1137),
        ("[[[[8,7],[7,7]],[[8,6],[7,7]]],[[[0,7],[6,6]],[8,7]]]", 3488),
    ]

    for test_number, expected_magnitude in magnitude_test_cases:
        assert calculate_magnitude(test_number) == expected_magnitude
