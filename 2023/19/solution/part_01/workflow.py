from typing import Callable

from final_type import FinalType
from gear import Gear


class Workflow:
    __registered_processes = {}

    @classmethod
    def register(cls, name: str, process: Callable[[Gear], FinalType]) -> None:
        Workflow.__registered_processes[name] = process

    @staticmethod
    def get(name: str) -> Callable[[Gear], FinalType]:
        return Workflow.__registered_processes[name]

    @staticmethod
    def process(gear: Gear) -> FinalType:
        raise NotImplementedError("Must implement `process`")
