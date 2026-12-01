import re

from blueprint import Blueprint
from resources import Resources


class BlueprintFactory:
    @staticmethod
    def build(description: str) -> Blueprint:
        name, robots = description.split(": ")
        uid = int(name.split(" ")[-1])

        ore, clay, obsidian, geode = robots.split(". ")

        ore_robot_match = re.match(r"Each ore robot costs (\d+) ore", ore)
        if ore_robot_match is None:
            raise ValueError(f"Invalid ore robot: {ore}")

        ore_robot_cost = {Resources.ORE: int(ore_robot_match.group(1))}

        clay_robot_match = re.match(r"Each clay robot costs (\d+) ore", clay)
        if clay_robot_match is None:
            raise ValueError(f"Invalid clay robot: {clay}")

        clay_robot_cost = {Resources.ORE: int(clay_robot_match.group(1))}

        obsidian_robot_match = re.match(r"Each obsidian robot costs (\d+) ore and (\d+) clay", obsidian)
        if obsidian_robot_match is None:
            raise ValueError(f"Invalid obsidian robot: {obsidian}")

        obsidian_robot_cost = {
            Resources.CLAY: int(obsidian_robot_match.group(2)),
            Resources.ORE: int(obsidian_robot_match.group(1))
        }

        geode_robot_match = re.match(r"Each geode robot costs (\d+) ore and (\d+) obsidian", geode)
        if geode_robot_match is None:
            raise ValueError(f"Invalid geode robot: {geode}")

        geode_robot_cost = {
            Resources.OBSIDIAN: int(geode_robot_match.group(2)),
            Resources.ORE: int(geode_robot_match.group(1))
        }

        return Blueprint(
            uid=uid,
            costs={
                Resources.GEODE: geode_robot_cost,
                Resources.OBSIDIAN: obsidian_robot_cost,
                Resources.CLAY: clay_robot_cost,
                Resources.ORE: ore_robot_cost
            }
        )
