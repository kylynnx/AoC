from resources import Resources


class Blueprint:
    def __init__(self, uid: int, costs: dict[Resources, dict[Resources, int]]) -> None:
        self._uid = uid
        self._costs = costs

        self._robot_limits = {
            Resources.OBSIDIAN: self._costs[Resources.GEODE][Resources.OBSIDIAN],
            Resources.CLAY: self._costs[Resources.OBSIDIAN][Resources.CLAY],
            Resources.ORE: max(
                self._costs[Resources.CLAY][Resources.ORE],
                self._costs[Resources.OBSIDIAN][Resources.ORE],
                self._costs[Resources.GEODE][Resources.ORE]
            ),
            Resources.GEODE: 100000  # functionally infinite
        }

    @property
    def uid(self) -> int:
        return self._uid

    @property
    def costs(self) -> dict[Resources, dict[Resources, int]]:
        return self._costs

    @property
    def robot_limits(self) -> dict[Resources, int]:
        return self._robot_limits
