import re


class Instruction:
    def __init__(self, instruction_string: str) -> None:
        re_match = re.match(r"^([a-z]{4}) (\d+) (\d+) (\d+)", instruction_string)

        if re_match is None:
            raise ValueError(f"Invalid instruction: {instruction_string}")

        self.name = re_match.group(1)
        self.arguments = [int(re_match.group(2)), int(re_match.group(3)), int(re_match.group(4))]
