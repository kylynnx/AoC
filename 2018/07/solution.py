import re
from collections import defaultdict


class Sleigh:
    def __init__(self, instructions: list[str]) -> None:
        self._dependencies = defaultdict(set)
        self._finished = list()
        self._unfinished = set()
        self.build_time = 0

        for instruction in instructions:
            re_match = re.match(r"^Step ([A-Z]) must be finished before step ([A-Z]) can begin.$", instruction)

            self._dependencies[re_match.group(2)].add(re_match.group(1))
            self._unfinished.add(re_match.group(1))
            self._unfinished.add(re_match.group(2))

    @property
    def order(self) -> str:
        return "".join(self._finished)

    def solve(self) -> None:
        while self._unfinished:
            finishable = min(_ for _ in self._unfinished if all(dep in self._finished for dep in self._dependencies[_]))
            self._finished.append(finishable)
            self._unfinished.remove(finishable)

    def reset(self) -> None:
        self._unfinished.update(self._finished)
        self._finished.clear()
        self.build_time = -1

    def build(self, workers: int, offset: int) -> None:
        ongoing_work = []
        in_work = set()
        while self._unfinished or ongoing_work:
            self.build_time += 1
            ongoing_work = [(step, time_left - 1) for step, time_left in ongoing_work]
            finished = sorted([step for step, time_left in ongoing_work if time_left == 0])
            ongoing_work = [(step, time_left) for step, time_left in ongoing_work if time_left > 0]

            self._finished += finished
            self._unfinished.difference_update(finished)

            if available_workers := (workers - len(ongoing_work)):
                finishable = [
                    _ for _ in self._unfinished if all(dep in self._finished for dep in self._dependencies[_])
                ][:available_workers]

                for step in finishable:
                    in_work.add(step)
                    ongoing_work.append((step, ord(step) - ord("A") + offset + 1))
            self._unfinished.difference_update(in_work)


def main(filename: str, workers: int, offset: int) -> None:
    with open(filename) as f:
        instructions = [_.strip() for _ in f.readlines()]

    sleigh = Sleigh(instructions)
    sleigh.solve()
    print(f"The instructions must be solved in this order: '{sleigh.order}'.")

    sleigh.reset()
    sleigh.build(workers=workers, offset=offset)
    print(f"With {workers} workers it takes {sleigh.build_time} seconds to complete the instructions.")


if __name__ == "__main__":
    main("test.txt", workers=2, offset=0)
    main("input.txt", workers=5, offset=60)
