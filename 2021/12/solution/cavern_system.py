from collections import defaultdict
from string import ascii_lowercase


class CavernSystem:
    def __init__(self) -> None:
        self._small_caverns = set()
        self._big_caverns = set()
        self._edges = defaultdict(set)

    @property
    def get_small_caverns(self) -> set[str]:
        return self._small_caverns

    def get_connected_nodes(self, source: str) -> set[str]:
        return self._edges[source]

    def add_edge(self, source: str, target: str) -> None:
        self._edges[source].add(target)
        self._edges[target].add(source)
        self._add_node(source)
        self._add_node(target)

    def _add_node(self, node: str) -> None:
        if all(letter in ascii_lowercase for letter in node):
            self._small_caverns.add(node)
        else:
            self._big_caverns.add(node)
