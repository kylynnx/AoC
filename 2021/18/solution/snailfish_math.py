import re


def _add(a: str, b: str) -> str:
    return f"[{a},{b}]"


def add(a: str, b: str) -> str:
    return _reduce(_add(a, b))


def split(snailfish_number: str) -> str:
    match_to_explode = re.search(pattern=r"(\d{2,})", string=snailfish_number)
    if match_to_explode is not None:
        number = int(match_to_explode.group(1))
        left = number // 2
        right = number - left

        snailfish_number =  (
            snailfish_number[:match_to_explode.start()]
            + f"[{left},{right}]"
            + snailfish_number[match_to_explode.end():]
        )

    return snailfish_number


def _explode(snailfish_number: str) -> str:
    offset = 0

    for pair in re.findall(pattern=r"\[\d+,\d+\]", string=snailfish_number):
        pair_match = re.search(rf"{re.escape(pair)}", snailfish_number[offset:])
        if pair_match is None:
            raise ValueError("This is only here for static code checker!")

        open_brackets = snailfish_number[:pair_match.start() + offset].count("[")
        closed_brackets = snailfish_number[:pair_match.start() + offset].count("]")

        if open_brackets - closed_brackets >= 4:
            explode_left, explode_right = eval(pair_match.group())
            remainder_left = snailfish_number[:pair_match.start() + offset][::-1]
            remainder_right = snailfish_number[pair_match.end() + offset:]

            search_left = re.search(r"\d+", remainder_left)
            if search_left is not None:
                explode_left += int(remainder_left[search_left.start():search_left.end()][::-1])
                remainder_left = (
                    f"{remainder_left[:search_left.start()]}{str(explode_left)[::-1]}{remainder_left[search_left.end():]}"
                )

            search_right = re.search(r"\d+", remainder_right)
            if search_right is not None:
                explode_right += int(remainder_right[search_right.start():search_right.end()])
                remainder_right = (
                    f"{remainder_right[:search_right.start()]}{explode_right}{remainder_right[search_right.end():]}"
                )
            snailfish_number = f"{remainder_left[::-1]}0{remainder_right}"
            break
        else:
            offset += pair_match.end()

    return snailfish_number


def _reduce(snailfish_number: str) -> str:
    exploded_snailfish_number = _explode(snailfish_number)

    if exploded_snailfish_number != snailfish_number:
        return _reduce(exploded_snailfish_number)

    split_snailfish_number = split(snailfish_number)
    if split_snailfish_number != snailfish_number:
        return _reduce(split_snailfish_number)

    return snailfish_number


if __name__ == "__main__":
    explode_test_cases = [
        ("[[[[[9,8],1],2],3],4]", "[[[[0,9],2],3],4]"),
        ("[7,[6,[5,[4,[3,2]]]]]", "[7,[6,[5,[7,0]]]]"),
        ("[[6,[5,[4,[3,2]]]],1]", "[[6,[5,[7,0]]],3]"),
        ("[[3,[2,[1,[7,3]]]],[6,[5,[4,[3,2]]]]]", "[[3,[2,[8,0]]],[9,[5,[4,[3,2]]]]]"),
        ("[[3,[2,[8,0]]],[9,[5,[4,[3,2]]]]]", "[[3,[2,[8,0]]],[9,[5,[7,0]]]]"),
    ]

    for pre_explosion_test, expected_snailfish_number in explode_test_cases:
        assert _explode(pre_explosion_test) == expected_snailfish_number
