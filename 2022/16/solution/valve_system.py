from heapq import heappop_max, heappush_max
from collections import defaultdict
from itertools import combinations
from typing import NamedTuple

from dijkstar import Graph, find_path

from valve import Valve


class Connection(NamedTuple):
    distance: int
    flow_rate: int
    name: str


class Path(NamedTuple):
    flow: int
    time: int
    nodes: list[str]


class SetPath(NamedTuple):
    flow: int
    time: int
    nodes: set[str]


class ValveSystem:
    def __init__(self, valves: list[Valve], start_node: str = "AA", max_time: int = 30) -> None:
        self._start_node = start_node
        self._max_time = max_time

        self._valves: dict[str, Valve] = {_.name: _ for _ in valves}
        self._non_broken_valves = set(_.name for _ in valves if _.flow_rate != 0)
        self._valve_map = self._build_valve_map()

        self._paths: list[SetPath] = []

    def _build_valve_map(self) -> dict[str, set[Connection]]:
        simple_graph = Graph(undirected=True)

        valve_map = defaultdict(set)

        for valve_name, valve in self._valves.items():
            for neighbor in valve.tunnels:
                simple_graph.add_edge(valve_name, neighbor, 1)

        for valve_name in self._non_broken_valves:
            _path = find_path(simple_graph, self._start_node, valve_name)
            if _path.total_cost <= self._max_time:
                valve_map[self._start_node].add(Connection(_path.total_cost, self._valves[valve_name].flow_rate, valve_name))

        for start, end in combinations(self._non_broken_valves, 2):
            _path = find_path(simple_graph, start, end)
            if _path.total_cost <= self._max_time:
                valve_map[start].add(Connection(_path.total_cost, self._valves[end].flow_rate, end))
                valve_map[end].add(Connection(_path.total_cost, self._valves[start].flow_rate, start))

        return valve_map

    def get_max_flow(self) -> int:
        if not self._paths:
            self._paths = self._find_paths()

        return max(_.flow for _ in self._paths)

    def _find_paths(self, excluded_valves: set[str] | None = None) -> list[SetPath]:
        paths = []
        queue = []
        heappush_max(queue, Path(flow=0, time=0, nodes=[self._start_node]))

        if excluded_valves is None:
            excluded_valves = set()

        while queue:
            path = heappop_max(queue)
            paths.append(SetPath(flow=path.flow, time=path.time, nodes=set(path.nodes[1:])))

            next_paths = self._get_next_paths(path, excluded_valves=excluded_valves)

            for path in next_paths:
                heappush_max(queue, path)

        return paths

    def _get_next_paths(self, path: Path, excluded_valves: set[str]) -> list[Path]:
        possible_next_nodes = [
            _ for _ in self._valve_map[path.nodes[-1]] if _.name not in path.nodes and _.name not in excluded_valves
        ]

        next_paths = []
        for time_delta, flow_rate, next_valve in possible_next_nodes:
            if (next_time := path.time + time_delta + 1) >= self._max_time:
                continue

            next_nodes = path.nodes + [next_valve]
            next_flow = path.flow + (flow_rate * (self._max_time - path.time - time_delta - 1))

            next_paths.append(Path(flow=next_flow, time=next_time, nodes=next_nodes))

        return next_paths
