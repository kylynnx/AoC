from dijkstar import Graph, find_path

from risk_level_map import RiskLevelMap


class CaveGraph:
    def __init__(self, risk_level_map: RiskLevelMap) -> None:
        directions = [1, -1, 1j, -1j]
        self._graph = Graph(undirected=False)
        self._target = risk_level_map.dim_x - 1 + 1j * (risk_level_map.dim_y - 1)

        for point in risk_level_map.risk_levels:
            for direction in directions:
                neighbor = point + direction

                if not (0 <= neighbor.real < risk_level_map.dim_x and 0 <= neighbor.imag < risk_level_map.dim_y):
                    continue

                self._graph.add_edge(u=point, v=neighbor, edge=risk_level_map.risk_levels[neighbor])

        self._risk_level = None

    @property
    def risk_level(self) -> int:
        if self._risk_level is None:
            path_info = find_path(self._graph, s=0, d=self._target)
            self._risk_level = path_info.total_cost

        return self._risk_level
