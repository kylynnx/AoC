class Valve:
    def __init__(self, name: str, flow_rate: int, tunnels: list[str]) -> None:
        self._name = name
        self._flow_rate = flow_rate
        self._tunnels = tunnels

    @property
    def name(self) -> str:
        return self._name

    @property
    def flow_rate(self) -> int:
        return self._flow_rate

    @property
    def tunnels(self) -> list[str]:
        return self._tunnels
