from typing import Callable, Any

# After years of trying to get around using z3 laziness finally won:
from z3 import ArithRef, Real, Solver


class VariableDict[T: Callable[[Any, Any], ArithRef]]:
    def __init__(self, var_tyype: T = Real) -> None:
        self._variables: dict[str, tuple[ArithRef, ArithRef]] = {}
        self._var_type = var_tyype

    def contains(self, name: str) -> bool:
        return name in self._variables

    def get(self, name: str) -> tuple[ArithRef, ArithRef]:
        if name in self._variables:
            return self._variables[name]

        x = self._var_type(f"{name}_x")
        y = self._var_type(f"{name}_y")

        self._variables[name] = (x, y)

        return x, y


def main(filename: str) -> None:
    with open(filename, "r") as file:
        lines = [_.strip() for _ in file.readlines()]

    variables = VariableDict()
    solver = Solver()

    for line in lines:
        name, instruction = line.split(" is ")
        var_x, var_y = variables.get(name)

        if instruction.startswith("at"):
            x, y = map(int, instruction[3:].split(","))
            solver.add(var_x == x)
            solver.add(var_y == y)

        elif instruction.startswith("between"):
            left, right = instruction[8:].split(" and ")
            var_left_x, var_left_y = variables.get(left)
            var_right_x, var_right_y = variables.get(right)

            solver.add(var_x == (var_left_x + var_right_x) / 2)
            solver.add(var_y == (var_left_y + var_right_y) / 2)

        else:
            delta, other = instruction.split(" from ")
            delta_x, delta_y = map(int, delta.split(","))
            other_x, other_y = variables.get(other)

            solver.add(var_x == other_x + delta_x)
            solver.add(var_y == other_y + delta_y)

    solver.check()
    model = solver.model()
    shovel_x, shovel_y = variables.get("SHOVEL")
    print(f"The emergency shovel is at {model[shovel_x]},{model[shovel_y]}.")

    if not variables.contains("X"):
        print("Cannot locate the barrel of quantum uncertainty.")
        return

    quantum_barrel_x, quantum_barrel_y = variables.get("X")
    print(f"The quantum uncertainty barrel is buried at {model[quantum_barrel_x]},{model[quantum_barrel_y]}.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
