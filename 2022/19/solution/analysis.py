from blueprint import Blueprint
from resources import Resources
from state import State


def analyze_blueprint(blueprint: Blueprint, states: list[State], remaining_time: int) -> int:
    current_state = states[-1]
    remaining_time -= 1
    options = []

    if remaining_time >= 0:
        for robot, cost in blueprint.costs.items():
            if not current_state.robots[robot] < blueprint.robot_limits[robot]:
                continue

            if any(current_state.resources[resource] < amount for resource, amount in cost.items()):
                continue

            if robot in current_state.ignored:
                continue

            options.append(robot)

        if Resources.GEODE in options:
            options = [Resources.GEODE]
        elif remaining_time < 1:
            options = []
        else:
            if (current_state.robots[Resources.CLAY] > 3 or current_state.robots[Resources.OBSIDIAN] > 0
                or Resources.OBSIDIAN in options) and Resources.ORE in options:
                options.remove(Resources.ORE)

            if (current_state.robots[Resources.OBSIDIAN] > 3 or current_state.robots[Resources.GEODE] > 0
                or Resources.GEODE in options) and Resources.CLAY in options:
                options.remove(Resources.CLAY)

        do_nothing_state = current_state.copy()
        for resource, amount in do_nothing_state.robots.items():
            do_nothing_state.resources[resource] += amount

        do_nothing_state.ignored += options
        results = [
            analyze_blueprint(blueprint=blueprint, states=states + [do_nothing_state], remaining_time=remaining_time)
        ]

        for option in options:
            next_state = do_nothing_state.copy()
            next_state.ignored = []
            next_state.robots[option] += 1

            for resource, amount in blueprint.costs[option].items():
                next_state.resources[resource] -= amount

            results.append(
                analyze_blueprint(blueprint=blueprint, states=states + [next_state], remaining_time=remaining_time)
            )

        return max(results)

    return states[-1].resources[Resources.GEODE]
