from valve_factory import ValveFactory
from valve_system import ValveSystem


class ValveSystemFactory:
    def __init__(self, valve_factory: ValveFactory | None = None) -> None:
        self._valve_factory = valve_factory or ValveFactory()


    def load[T: ValveSystem](self, filename: str, system_type: type[T]) -> T:
        with open(filename, "r") as f:
            valve_configs = [_.strip() for _ in f.readlines()]

        valves = [self._valve_factory.load_valve(_) for _ in valve_configs]

        return system_type(valves=valves)
