from abc import abstractmethod, ABC
from copy import copy

from registers import Registers


class Operation(ABC):
    op_name: str | None = None
    op_code: int | None = None
    operations = []
    operations_by_op_code = {}
    operations_by_name = {}

    @classmethod
    def __init_subclass__(cls, **kwargs) -> None:
        if cls.op_name is None:
            raise ValueError("Operation Name not set.")
        super().__init_subclass__()

        Operation.register_operation(cls)

    @classmethod
    def apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        result = copy(state)

        return cls._apply(state=result, a=a, b=b, c=c)

    @classmethod
    @abstractmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        raise NotImplementedError()

    @classmethod
    def register_operation(cls, klass: type[Operation]):
        cls.operations.append(klass)
        cls.operations_by_name[klass.op_name] = klass

    @classmethod
    def sort_operations(cls) -> None:
        cls.operations.sort(key=lambda _: _.op_code)

    @classmethod
    def setup_op_code_lookup(cls) -> None:
        cls.operations_by_op_code = {_.op_code: _ for _ in cls.operations}


class AddRegister(Operation):
    op_name = "addr"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a] + state[b]
        return state


class AddImmediate(Operation):
    op_name = "addi"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a] + b
        return state


class MultiplyRegister(Operation):
    op_name = "mulr"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a] * state[b]
        return state


class MultiplyImmediate(Operation):
    op_name = "muli"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a] * b
        return state


class BitwiseAndRegister(Operation):
    op_name = "banr"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a] & state[b]
        return state


class BitwiseAndImmediate(Operation):
    op_name = "bani"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a] & b
        return state


class BitwiseOrRegister(Operation):
    op_name = "borr"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a] | state[b]
        return state


class BitwiseOrImmediate(Operation):
    op_name = "bori"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a] | b
        return state


class SetRegister(Operation):
    op_name = "setr"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = state[a]
        return state


class SetImmediate(Operation):
    op_name = "seti"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = a
        return state


class GreaterThanImmediateRegister(Operation):
    op_name = "gtir"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = int(a > state[b])
        return state


class GreaterThanRegisterImmediate(Operation):
    op_name = "gtri"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = int(state[a] > b)
        return state


class GreaterThanRegisterRegister(Operation):
    op_name = "gtrr"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = int(state[a] > state[b])
        return state


class EqualsImmediateRegister(Operation):
    op_name = "eqir"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = int(a == state[b])
        return state


class EqualsRegisterImmediate(Operation):
    op_name = "eqri"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = int(state[a] == b)
        return state


class EqualsRegisterRegister(Operation):
    op_name = "eqrr"

    @classmethod
    def _apply(cls, state: Registers, a: int, b: int, c: int) -> Registers:
        state[c] = int(state[a] == state[b])
        return state
