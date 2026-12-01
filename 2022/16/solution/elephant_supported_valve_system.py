from itertools import combinations

from valve import Valve
from valve_system import ValveSystem


class ElephantSupportedValveSystem(ValveSystem):
    def __init__(self, valves: list[Valve], start_node: str = "AA", max_time: int = 30, plan_time: int = 4) -> None:
        super().__init__(valves=valves, start_node=start_node, max_time=max_time-plan_time)

    def get_max_flow(self) -> int:
        if not self._paths:
            self._paths = sorted(self._find_paths(), reverse=True)

        # solution for me working alone
        my_optimal_path = self._paths[0]

        # optimal path for the elephant if I stick to my optimal path
        optimal_elephant_path = sorted(self._find_paths(excluded_valves=my_optimal_path.nodes), reverse=True)[0]

        # only consider paths that produce at least as much flow as the elephant while I am on the optimal path. By
        # definition every path with less flow cannot have a path for me with more flow than the above. So the solution
        # must be a combination of these paths:
        considered_paths = [_ for _ in self._paths if _.flow >= optimal_elephant_path.flow]

        return max(
            me.flow + elephant.flow for me, elephant in combinations(considered_paths, 2)
            if not me.nodes.intersection(elephant.nodes)
        )
