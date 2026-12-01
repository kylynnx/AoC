from itertools import permutations


def main(filename: str) -> None:
    with open(filename) as file:
        lines = [_.strip() for _ in file.readlines()]

    checksum = 0
    decoded_sum = 0
    for line in lines:
        scrambled_segments, outputs = line.split(" | ")
        scrambled_segments = scrambled_segments.split(" ")
        digit_mapping = determine_digit_mapping(scrambled_segments=scrambled_segments)

        outputs = outputs.split(" ")
        decoded = ""
        for output in outputs:
            digit = digit_mapping[output]
            if digit in {"1", "4", "7", "8"}:
                checksum += 1
            decoded += digit
        decoded_sum += int(decoded)

    print(f"The checksum of the segment display is {checksum}.")
    print(f"Decoding the messages sums to {decoded_sum}.")


class DigitMapping:
    def __init__(self) -> None:
        self._mapping = {}

    def __setitem__(self, key: str, value: str) -> None:
        for perm in permutations(key):
            self._mapping["".join(perm)] = value

    def __getitem__(self, key: str) -> str:
        return self._mapping[key]


def determine_digit_mapping(scrambled_segments: list[str]) -> DigitMapping:
    mapping = DigitMapping()

    eight = [_ for _ in scrambled_segments if len(_) == 7][0]
    scrambled_segments.remove(eight)
    mapping[eight] = "8"

    one = [_ for _ in scrambled_segments if len(_) == 2][0]
    scrambled_segments.remove(one)
    mapping[one] = "1"

    seven = [_ for _ in scrambled_segments if len(_) == 3][0]
    scrambled_segments.remove(seven)
    mapping[seven] = "7"

    letter_a = {_ for _ in seven if _ not in one}.pop()

    four = [_ for _ in scrambled_segments if len(_) == 4][0]
    scrambled_segments.remove(four)
    mapping[four] = "4"

    three = [_ for _ in scrambled_segments if len(_) == 5 and all(l in _ for l in one)][0]
    scrambled_segments.remove(three)
    mapping[three] = "3"

    letter_b = {_ for _ in four if _ not in one and _ not in three}.pop()

    nine = [_ for _ in scrambled_segments if len(_) == 6 and all(l in _ for l in four)][0]
    scrambled_segments.remove(nine)
    mapping[nine] = "9"

    letter_g = {_ for _ in nine if _ not in four and _ != letter_a}.pop()

    zero = [_ for _ in scrambled_segments if len(_) == 6 and all(l in _ for l in one)][0]
    scrambled_segments.remove(zero)
    mapping[zero] = "0"

    letter_e = {_ for _ in zero if _ not in one and _ not in {letter_a, letter_b, letter_g}}.pop()

    two = [_ for _ in scrambled_segments if len(_) == 5 and letter_e in _][0]
    scrambled_segments.remove(two)
    mapping[two] = "2"

    five = [_ for _ in scrambled_segments if len(_) == 5][0]
    scrambled_segments.remove(five)
    mapping[five] = "5"

    six = scrambled_segments.pop()
    mapping[six] = "6"

    return mapping


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
