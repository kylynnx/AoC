from instruction import Instruction


class Machine:
    def __init__(self, pointer: int, instructions: list[Instruction], register_count: int = 6) -> None:
        self._registers = [0] * register_count
        self._pointer = 0
        self._pointer_register = pointer
        self._instructions = instructions
        self._instruction_count = len(instructions)

    def run(self) -> None:
        while 0 <= self._pointer < self._instruction_count:
            instruction = self._instructions[self._pointer]
            self._registers[self._pointer_register] = self._pointer
            getattr(self, instruction.name)(*instruction.arguments)
            self._pointer = self._registers[self._pointer_register] + 1

    def get_register(self, register: int) -> int:
        return self._registers[register]

    def addi(self, a: int, b: int, c: int) -> None:
        self._registers[c] = self._registers[a] + b

    def addr(self, a: int, b: int, c: int) -> None:
        self._registers[c] = self._registers[a] + self._registers[b]

    def eqrr(self, a: int, b: int, c: int) -> None:
        self._registers[c] = (self._registers[a] == self._registers[b])

    def gtrr(self, a: int, b: int, c: int) -> None:
        self._registers[c] = (self._registers[a] > self._registers[b])

    def muli(self, a: int, b: int, c: int) -> None:
        self._registers[c] = self._registers[a] * b

    def mulr(self, a: int, b: int, c: int) -> None:
        self._registers[c] = self._registers[a] * self._registers[b]

    def seti(self, a: int, _: int, c: int) -> None:
        self._registers[c] = a

    def setr(self, a: int, _: int, c: int) -> None:
        self._registers[c] = self._registers[a]
