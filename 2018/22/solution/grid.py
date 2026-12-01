from dijkstar import Graph, find_path

from point import Point
from region_type import MouthRegion, RegionType, TargetRegion
from tools import Tool


class Grid:
    def __init__(self, target: Point, depth: int) -> None:
        self.mouth = Point(0, 0)
        self.target = target
        self._depth = depth
        self._geo_constant_x = 16807
        self._geo_constant_y = 48271
        self._erosion_modulus = 20183
        self._region_modulus = 3

        self._dim_x = target.x + 1
        self._dim_y = target.y + 1

        self._terrain: dict[Point, type[RegionType]] = {self.mouth: MouthRegion, self.target: TargetRegion}
        self._erosion_levels = {}
        self._geological_index = {}

        setup_corner = target * 2
        self._setup(setup_corner.x, setup_corner.y)
        self._graph = Graph(undirected=False)
        self._build_graph(setup_corner.x, setup_corner.y)

    def get_region_type(self, position: Point) -> type[RegionType]:
        if position not in self._terrain:
            self._terrain[position] = self._determine_region_type(position)

        return self._terrain[position]

    def get_erosion_level(self, position: Point) -> int:
        if position not in self._erosion_levels:
            self._erosion_levels[position] = self._determine_erosion_level(position)

        return self._erosion_levels[position]

    def get_geological_index(self, position: Point) -> int:
        if position not in self._geological_index:
            self._geological_index[position] = self._determine_geological_index(position)

        return self._geological_index[position]

    def _determine_region_type(self, position: Point) -> type[RegionType]:
        erosion_level = self.get_erosion_level(position)
        region_type = RegionType.region_lookup[erosion_level % self._region_modulus]

        return region_type

    def _determine_erosion_level(self, position: Point) -> int:
        erosion_level = self.get_geological_index(position) + self._depth
        erosion_level %= self._erosion_modulus

        return erosion_level

    def _determine_geological_index(self, position: Point) -> int:
        if position == self.mouth or position == self.target:
            return 0

        if position.x == 0:
            geological_index = position.y * self._geo_constant_y
        elif position.y == 0:
            geological_index = position.x * self._geo_constant_x
        else:
            geological_index = self.get_erosion_level(position + Point(-1, 0))
            geological_index *= self.get_erosion_level(position + Point(0, -1))

        return geological_index

    def _setup(self, dim_x: int | None = None, dim_y: int | None = None) -> None:
        for x in range(dim_x or self._dim_x):
            for y in range(dim_y or self._dim_y):
                position = Point(x, y)
                self.get_region_type(position)

    def _build_graph(self, dim_x: int, dim_y: int) -> None:
        for x in range(dim_x):
            for y in range(dim_y):
                start = Point(x, y)
                allowed_gear = self._terrain[start].allowed_gear
                neighbors = [
                    start + Point(-1, 0),
                    start + Point(1, 0),
                    start + Point(0, -1),
                    start + Point(0, 1),
                ]
                neighbors = [_ for _ in neighbors if 0 <= _.x < dim_x  and 0 <= _.y < dim_y]

                for neighbor in neighbors:
                    neighbor_tools = self._terrain[neighbor].allowed_gear

                    for tool in neighbor_tools:
                        if tool in allowed_gear:
                            self._graph.add_edge((start, tool), (neighbor, tool), 1)

                            for gear in allowed_gear:
                                if gear == tool:
                                    continue
                                self._graph.add_edge((start, gear), (neighbor, tool), 8)

    def get_risk_level(self) -> int:
        risk_level = sum(
            region_type.risk_level for position, region_type in self._terrain.items()
            if (
                self.mouth.x <= position.x <= self.target.x
                and
                self.mouth.y <= position.y <= self.target.y
            )
        )

        return risk_level

    def find_shortest_path(self, source: tuple[Point, Tool], target: tuple[Point, Tool]) -> int:
        path = find_path(graph=self._graph, s=source, d=target)
        return path.total_cost
