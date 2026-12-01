import string

from operations import Operation
from registers import Registers
from sample import Sample


def main(filename: str) -> None:
    with open(filename) as f:
        samples, test_program = f.read().split("\n\n\n\n")

    samples = [Sample(_) for _ in samples.split("\n\n")]

    for sample in samples:
        for operation in Operation.operations:
            sample.check_operation(operation)

    samples_with_three_matching_operations = len([_ for _ in samples if len(_.matching_op_names) >= 3])
    print(f"In this input {samples_with_three_matching_operations} samples behave like three or more opcodes.")

    identify_operations(samples=samples)
    final_state = run_program(test_program)
    print(f"After running the test program register 0 contains the value {final_state[0]}.")


def identify_operations(samples: list[Sample]) -> None:
    while any(_.op_code is None for _ in Operation.operations):
        unique_op_name_samples = [_ for _ in samples if len(_.matching_op_names) == 1 and _.op_name is None]
        op_codes = set(_.op_code for _ in unique_op_name_samples)

        for op_code in op_codes:
            op_code_samples = [_ for _ in unique_op_name_samples if _.op_code == op_code]
            op_names = set(_.matching_op_names[0] for _ in op_code_samples)

            if len(op_names) > 1:
                raise ValueError()

            op_name = op_names.pop()
            Operation.operations_by_name[op_name].op_code = op_code

            for sample in op_code_samples:
                sample.op_name = op_name

            for sample in samples:
                if sample in op_code_samples:
                    continue

                sample.remove_matching_op_name(op_name)

    Operation.setup_op_code_lookup()


def run_program(program: str) -> list[int]:
    lines = program.split("\n")

    state: Registers = [0, 0, 0, 0]

    for line in lines:
        op_code_str, *values = line.split(" ")
        op_code: int = int(op_code_str)
        instructions = {name: int(value) for name, value in zip(string.ascii_lowercase, values)}
        state = Operation.operations_by_op_code[op_code].apply(state, **instructions)

    return state


if __name__ == "__main__":
    main("../input.txt")
