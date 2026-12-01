import re
import string

from operations import Operation
from registers import Registers


class Sample:
    def __init__(self, sample_string: str) -> None:
        before, instructions, after = sample_string.split("\n")
        self.before = self._load_state(before, name="Before")
        self.after = self._load_state(after, name="After")

        op_code_str, *values = instructions.split(" ")
        self.op_code = int(op_code_str)
        self.instructions = {name: int(value) for name, value in zip(string.ascii_lowercase, values)}

        self.matching_op_names = []
        self.op_name = None

    @staticmethod
    def _load_state(state_string: str, name: str) -> Registers:
        re_match = re.match(fr"^{name}:\s+\[([0-9,\s]+)]$", state_string)

        if re_match is None:
            raise ValueError(f"Invalid state string: {state_string}")

        return [int(_) for _ in re_match.group(1).split(", ")]

    def check_operation(self, operation: type[Operation]) -> None:
        result = operation.apply(state=self.before, **self.instructions)

        if result == self.after:
            self.matching_op_names.append(operation.op_name)

    def remove_matching_op_name(self, name: str) -> None:
        if name in self.matching_op_names:
            self.matching_op_names.remove(name)
