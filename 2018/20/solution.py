from enum import Enum

from networkx import Graph, shortest_path_length


def main(filename: str) -> None:
    with open(filename) as f:
        map_regex = f.read()[1:-1]

    graph = build_graph(map_regex)
    furthest_room_distance = find_furthest_room_distance(graph)
    print(f"The furthest room is {furthest_room_distance} doors away.")

    rooms_in_range = find_rooms_with_min_distance(graph, distance=1000)
    print(f"In total {rooms_in_range} rooms lie behind more than 1000 doors.")


class Direction(Enum):
    E = 1
    W = -1
    N = 1j
    S = -1j


def build_graph(map_regex: str) -> Graph:
    graph = Graph()
    positions = {0}
    stack = []
    starts = {0}
    ends = set()

    for character in map_regex:
        try:
            direction = Direction[character]
            graph.add_edges_from((_, _ + direction.value) for _ in positions)
            positions = {_ + direction.value for _ in positions}
        except KeyError:
            match character:
                case ")":
                    positions.update(ends)
                    starts, ends = stack.pop()
                case "|":
                    ends.update(positions)
                    positions = starts
                case "(":
                    stack.append((starts, ends))
                    starts, ends = positions, set()
                case _:
                    pass

    return graph


def find_furthest_room_distance(graph: Graph) -> int:
    paths = shortest_path_length(graph, 0)
    return max(paths.values())


def find_rooms_with_min_distance(graph: Graph, distance: int) -> int:
    paths = shortest_path_length(graph, 0)

    return sum([_ >= distance for _ in paths.values()])


if __name__ == "__main__":
    test_cases = [
        ("WNE", 3),
        ("ENWWW(NEEE|SSE(EE|N))", 10),
        ("ENNWSWW(NEWS|)SSSEEN(WNSE|)EE(SWEN|)NNN", 18),
        ("ESSWWN(E|NNENN(EESS(WNSE|)SSS|WWWSSSSE(SW|NNNE)))", 23),
        ("WSSEESWWWNW(S|NENNEEEENN(ESSSSW(NWSW|SSEN)|WSWWN(E|WWS(E|SS))))", 31),
    ]

    for test_map, expected_distance in test_cases:
        test_graph = build_graph(test_map)
        assert find_furthest_room_distance(test_graph) == expected_distance

    main("input.txt")
