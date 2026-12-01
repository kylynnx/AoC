from typing import Callable

from range_gear import RangeGear


class RangeWorkflow:
    __registered_workflows = {}

    @classmethod
    def register(cls, name: str, process: Callable[[RangeGear], list[RangeGear]]) -> None:
        RangeWorkflow.__registered_workflows[name] = process

    @staticmethod
    def get(name: str) -> Callable[[RangeGear], list[RangeGear]]:
        return RangeWorkflow.__registered_workflows[name]
