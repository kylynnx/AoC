from dijkstar import find_path

from graph_factory import GraphFactory
from heat_loss_map import HeatLossMap


def main(filename: str) -> None:
    heat_loss_map = HeatLossMap(filename)

    start = (0, 0)
    end = (heat_loss_map.dim_x - 1, heat_loss_map.dim_y - 1)
    graph_factory = GraphFactory(min_steps=4, max_steps=10)
    graph = graph_factory.get_graph(heat_loss_map=heat_loss_map)
    path_info = find_path(graph=graph, s=start, d=end)

    print(f"With the ultra crucible the minimal heat loss is {path_info.total_cost}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
