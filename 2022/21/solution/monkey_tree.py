def add(x: int, y: int) -> int:
    return x + y


def subtract(x: int, y: int) -> int:
    return x - y


def multiply(x: int, y: int) -> int:
    return x * y


def divide(x: int, y: int) -> int:
    return x // y


class MonkeyTree:
    def __init__(self, input_file: str) -> None:
        self._values = {}
        with open(input_file) as f:
            monkey_descriptions = [_.strip() for _ in f.readlines()]

        raw_monkeys = {name: job for name, job in [monkey.split(": ") for monkey in monkey_descriptions]}
        self._monkeys = {}

        for name, job in raw_monkeys.items():
            if "+" in job:
                left, right = job.split(" + ")
                self._monkeys[name] = (add, left, right)
            elif "-" in job:
                left, right = job.split(" - ")
                self._monkeys[name] = (subtract, left, right)
            elif "*" in job:
                left, right = job.split(" * ")
                self._monkeys[name] = (multiply, left, right)
            elif "/" in job:
                left, right = job.split(" / ")
                self._monkeys[name] = (divide, left, right)
            else:
                self._monkeys[name] = int(job)

    def get_value(self, name: str) -> tuple[int, bool]:
        if name not in self._monkeys:
            raise KeyError(f"Unknown monkey '{name}'")

        monkey = self._monkeys[name]

        if isinstance(monkey, int):
            self._values[name] = monkey, name == "humn"
            return monkey, name == "humn"

        func, left, right = monkey
        left_value, left_contains_human = self.get_value(left)
        right_value, right_contains_human = self.get_value(right)
        value = func(left_value, right_value)
        contains_human = left_contains_human or right_contains_human
        self._values[name] = value, contains_human

        return value, contains_human

    def make_equality_pass(self, name: str) -> int:
        _, contains_human = self._values[name]

        if not contains_human:
            raise ValueError("Cannot make equality pass. Does not contain me.")

        func, left, right = self._monkeys[name]

        left_value, left_contains_human = self._values[left]
        right_value, right_contains_human = self._values[right]

        if left_contains_human:
            return self._make(value=right_value, name=left)

        return self._make(value=left_value, name=right)

    def _make(self, value: int, name: str) -> int:
        if name == "humn":
            return value

        func, left, right = self._monkeys[name]
        left_value, left_contains_human = self._values[left]
        right_value, right_contains_human = self._values[right]

        if left_contains_human:
            if func == add:
                new_value = value - right_value
            elif func == subtract:
                new_value = value + right_value
            elif func == multiply:
                new_value = value // right_value
            else:
                new_value = value * right_value

            return self._make(value=new_value, name=left)

        if func == add:
            new_value = value - left_value
        elif func == subtract:
            new_value = left_value - value
        elif func == multiply:
            new_value = value // left_value
        else:
            new_value = left_value // value

        return self._make(value=new_value, name=right)
