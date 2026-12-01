from enum import Enum


class PulseType(Enum):
    LOW = 0
    HIGH = 1


class Pulse:
    def __init__(self, pulse_type: PulseType, source: str, target: str) -> None:
        self._pulse_type = pulse_type
        self._source = source
        self._target = target

    @property
    def pulse_type(self) -> PulseType:
        return self._pulse_type

    @property
    def source(self) -> str:
        return self._source

    @property
    def target(self) -> str:
        return self._target

    def __str__(self) -> str:
        return f'{self._source} -> {self._target}: {self._pulse_type.value}'
