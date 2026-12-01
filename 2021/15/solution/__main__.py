from cave_graph import CaveGraph
from risk_level_map_factory import RiskLevelMapFactory


def main(filename: str) -> None:
    risk_level_map = RiskLevelMapFactory.build(filename=filename)
    cave_graph = CaveGraph(risk_level_map=risk_level_map)
    print(f"The total risk level of this cave is {cave_graph.risk_level}.")

    extended_risk_map = risk_level_map.extend(factor=5)
    extended_cave_graph = CaveGraph(risk_level_map=extended_risk_map)
    print(f"Taking the extended cave in account, the risk level is {extended_cave_graph.risk_level}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
