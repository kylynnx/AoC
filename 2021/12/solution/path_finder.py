from functools import cache

from cavern_system import CavernSystem


class PathFinder:
    def __init__(self, cavern_system: CavernSystem):
        self._system = cavern_system

    def find_all_valid_paths(self, start: str, end: str, allow_one_small_twice: bool = False) -> int:
        @cache
        def count_paths(origin: str, seen_nodes: frozenset[str], allow_twice: bool) -> int:
            n_paths = 0

            if origin.islower():
                seen_nodes = seen_nodes.union({origin})

            for connected_node in self._system.get_connected_nodes(origin):
                if connected_node == end:
                    n_paths += 1
                elif connected_node not in seen_nodes:
                    n_paths += count_paths(origin=connected_node, seen_nodes=seen_nodes, allow_twice=allow_twice)
                elif connected_node != start and allow_twice:
                    n_paths += count_paths(origin=connected_node, seen_nodes=seen_nodes, allow_twice=False)

            return n_paths

        initial_seen: frozenset[str] = frozenset()
        return count_paths(origin=start, seen_nodes=initial_seen, allow_twice=allow_one_small_twice)
