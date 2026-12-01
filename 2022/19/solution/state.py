from resources import Resources


class State:
    def __init__(self, robots: dict[Resources, int], resources: dict[Resources, int], ignored: list[Resources]) -> None:
        self.robots = robots.copy()
        self.resources = resources.copy()
        self.ignored = ignored.copy()

    def __gt__(self, other: State) -> bool:
        return self.resources[Resources.GEODE] > other.resources[Resources.GEODE]

    def copy(self) -> State:
        return State(self.robots, self.resources, self.ignored)
