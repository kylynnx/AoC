from itertools import chain, combinations
from typing import Sized


class _BitMaskImpl:
    def __init__(self, zeros: int, ones: int) -> None:
        self._ones = ones
        self._zeros = zeros

    def apply(self, value: int) -> int:
        return self.overwrite_ones(value=value) & self._zeros

    def overwrite_ones(self, value: int) -> int:
        return value + (self._ones & ~value)


class BitMask(Sized):
    def __init__(self, bits: str) -> None:
        self._direct_mask = _BitMaskImpl(
            zeros = int(bits.replace("X", "1"), 2),
            ones = int(bits.replace("X", "0"), 2),
        )
        self._bits = bits
        self._length = len(bits)
        self.__address_masks = None

    def __len__(self) -> int:
        return self._length

    @property
    def _address_masks(self) -> list[_BitMaskImpl]:
        if self.__address_masks is None:
            floating_bits = [self._length - idx - 1 for idx, bit in enumerate(self._bits) if bit == "X"]
            power_set = list(
                chain.from_iterable(
                    combinations(floating_bits, r) for r in range(len(floating_bits) + 1)
                )
            )

            address_masks = []
            base = 2 ** (self._length + 1) - 1
            for combination in power_set:
                ones = sum(2 ** digit for digit in combination)
                zeros = base - sum(2 ** digit for digit in floating_bits if digit not in combination)
                address_masks.append(_BitMaskImpl(zeros=zeros, ones=ones))

            self.__address_masks = address_masks

        return self.__address_masks

    def apply_to_value(self, value: int) -> int:
        return self._direct_mask.apply(value)

    def apply_to_address(self, address: int) -> list[int]:
        base_address = self._direct_mask.overwrite_ones(value=address)
        return [mask.apply(base_address) for mask in self._address_masks]


class Computer:
    def __init__(self, length: int = 36) -> None:
        self._memory = {}
        self._mask = BitMask("X" * length)

    @property
    def memory_sum(self) -> int:
        return sum(self._memory.values())

    def run(self, instructions: list[str]) -> None:
        for instruction in instructions:
            if instruction.startswith("mask"):
                bits = instruction.split(" = ").pop()
                self._mask = BitMask(bits)
            else:
                address, value = instruction.split(" = ")
                address = int(address[4:-1])
                value = int(value)

                self._update_memory(address=address, value=value)

    def _update_memory(self, address: int, value: int) -> None:
        self._memory[address] = self._mask.apply_to_value(value)


class Version2Computer(Computer):
    def _update_memory(self, address: int, value: int) -> None:
        addresses = self._mask.apply_to_address(address=address)

        for address in addresses:
            self._memory[address] = value


def main(filename: str, run_version_2: bool = True) -> None:
    with open(filename) as f:
        instructions = [_.strip() for _ in f.readlines()]

    computer = Computer()
    computer.run(instructions)
    print(f"Applying the bit mask to the values leaves {computer.memory_sum} in the memory.")

    if not run_version_2:
        return

    version2_computer = Version2Computer()
    version2_computer.run(instructions)
    print(f"Using version 2 changes the memory to {version2_computer.memory_sum}.")


if __name__ == "__main__":
    main("test_version_1.txt", run_version_2=False)
    main("test_version_2.txt")
    main("input.txt")
