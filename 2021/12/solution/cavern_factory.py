from cavern_system import CavernSystem


class CavernFactory:
    @staticmethod
    def build(filename: str) -> CavernSystem:
        with open(filename) as f:
            connections = [_.strip() for _ in f.readlines()]

        cavern_system = CavernSystem()

        for connection in connections:
            start, end = connection.split("-")
            cavern_system.add_edge(start, end)

        return cavern_system
