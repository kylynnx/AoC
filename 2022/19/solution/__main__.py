from analysis import analyze_blueprint
from blueprint_factory import BlueprintFactory
from resources import Resources
from state import State


def main(input_file: str) -> None:
    with open(input_file) as f:
        descriptions = [_.strip() for _ in f.readlines()]

    blueprints = [BlueprintFactory.build(_) for _ in descriptions]

    quality_level = 0
    initial_state = State(
        robots={
            Resources.ORE: 1,
            Resources.CLAY: 0,
            Resources.OBSIDIAN: 0,
            Resources.GEODE: 0,
        },
        resources={
            Resources.ORE: 0,
            Resources.CLAY: 0,
            Resources.OBSIDIAN: 0,
            Resources.GEODE: 0,
        },
        ignored=[]
    )

    for blueprint in blueprints:
        quality_level += blueprint.uid * analyze_blueprint(
            blueprint=blueprint, states=[initial_state], remaining_time=24
        )

    print(f"Summed quality level: {quality_level}")

    result = 1
    for blueprint in blueprints[:3]:
        result *= analyze_blueprint(blueprint=blueprint, states=[initial_state], remaining_time=32)

    print(f"Product of geode yields: {result}")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
