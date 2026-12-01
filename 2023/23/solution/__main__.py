from dijkstar import Graph
from networkx import DiGraph, all_simple_paths, path_weight

from graph_builder import GraphBuilder, Point
from graph_directer import GraphDirecter


def di_graph_add_edge(graph: DiGraph, start: Point, end: Point, capacity: int) -> None:
    graph.add_edge(start, end, capacity=capacity)


def graph_add_edge(graph: Graph, start: Point, end: Point, weight: int) -> None:
    graph.add_edge(start, end, weight)


def slippery_slopes(filename: str) -> None:
    graph_builder = GraphBuilder[Graph](filename, DiGraph, {}, di_graph_add_edge)
    graph = graph_builder.graph

    all_paths = all_simple_paths(graph, source=graph_builder.start, target=graph_builder.end)
    path_weights = [path_weight(graph, _, "capacity") for _ in all_paths]

    print(f"The longest scenic hike has {max(path_weights)} steps.")


def no_slopes(filename: str) -> None:
    graph_builder = GraphBuilder(filename, Graph, {"undirected": True}, graph_add_edge)

    undirected_graph = graph_builder.graph
    start = graph_builder.start
    end = graph_builder.end

    directed_graph = GraphDirecter.direct(undirected_graph, start, end, di_graph_add_edge)

    all_paths = all_simple_paths(directed_graph, source=graph_builder.start, target=graph_builder.end)
    path_weights = [path_weight(directed_graph, _, "capacity") for _ in all_paths]

    print(f"Ignoring the slopes the longest scenic hike has {max(path_weights)} steps.")


def main(filename: str) -> None:
    slippery_slopes(filename)
    no_slopes(filename)


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
