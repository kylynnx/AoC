from operator import add, mul


def main(filename: str) -> None:
    with open(filename) as f:
        exercises = [_.strip() for _ in f.readlines()]

    result = 0
    result_with_precedence = 0

    for exercise in exercises:
        tokens = [_ for _ in exercise.replace(" ", "")]

        partial_result = evaluate(tokens=tokens[:])
        result += partial_result

        partial_result_with_precedence = evaluate(tokens=tokens, precedence=True)
        result_with_precedence += partial_result_with_precedence

    print(f"The grand total is {result}.")
    print(f"The grand total with plus precedence is {result_with_precedence}.")


def evaluate(tokens: list[str], precedence: bool = False) -> int:
    multiplier = 1
    accumulator = 0
    operation = add

    while tokens:
        token = tokens.pop(0)

        if token.isdigit():
            value = int(token) * multiplier
            accumulator = operation(accumulator, value)

        elif token == '+':
            operation = add

        elif token == '*':
            if precedence:
                multiplier  = accumulator
                accumulator = 0
            else:
                operation = mul

        elif token == '(':
            value = evaluate(tokens=tokens, precedence=precedence) * multiplier
            accumulator = operation(accumulator, value)

        else:
            break

    return accumulator


if __name__ == "__main__":
    test_cases = [
        ("1 + 2 * 3 + 4 * 5 + 6", 71, 231),
        ("1 + (2 * 3) + (4 * (5 + 6))", 51, 51),
        ("2 * 3 + (4 * 5)", 26, 46),
        ("5 + (8 * 3 + 9 + 3 * 4 * 3)", 437, 1445),
        ("5 * 9 * (7 * 3 * 3 + 9 * 3 + (8 + 6 * 4))", 12240, 669060),
        ("((2 + 4 * 9) * (6 + 9 * 8 + 6) + 6) + 2 + 4 * 2", 13632, 23340),
    ]

    for test_expression, expected_result, expected_result_with_precedence in test_cases:
        test_tokens = [_ for _ in test_expression.replace(" ", "")]
        test_result = evaluate(test_tokens[:])
        assert test_result == expected_result

        assert evaluate(test_tokens, precedence=True) == expected_result_with_precedence

    main("input.txt")
