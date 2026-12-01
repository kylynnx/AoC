import re

from valve import Valve


class ValveFactory:
    def __init__(self, config_pattern: str | None = None) -> None:
        self._config_pattern = (
            config_pattern or r"Valve ([A-Z]+) has flow rate=(\d+); tunnels? leads? to valves? ([A-Z,\s]+)+$"
        )

    def load_valve(self, valve_config: str) -> Valve:
        config_match = re.match(self._config_pattern, valve_config)

        if config_match is None:
            raise ValueError(f"Invalid valve config: {valve_config}")

        return Valve(
            name=config_match.group(1), flow_rate=int(config_match.group(2)), tunnels=config_match.group(3).split(", ")
        )
