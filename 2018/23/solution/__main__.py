from collections import defaultdict
from itertools import combinations

from box import find_optimal_position
from nano_bot import NanoBot
from nano_bot_factory import NanoBotFactory


def main(filename: str) -> None:
    with open(filename) as f:
        nano_bot_metadata = [_.strip() for _ in f.readlines()]

    factory = NanoBotFactory()
    nano_bots = [factory.build_bot(specification=specification) for specification in nano_bot_metadata]
    distances = build_distance_map(nano_bots)
    units_in_range = {
        uid: sum(distance <= nano_bots[uid].signal_radius for distance in units.values()) + 1
        for uid, units in distances.items()
    }
    strongest_unit_uid = max(nano_bots, key=lambda bot: bot.signal_radius).uid

    units_in_range_of_strongest = units_in_range[strongest_unit_uid]
    print(f"The strongest unit has {units_in_range_of_strongest} in range.")

    position = find_optimal_position(nano_bots)
    print(f"The optimal position is at {position} with a distance of {abs(position)}.")


def build_distance_map(nano_bots: list[NanoBot]) -> dict[int, dict[int, int]]:
    distance_map = defaultdict(dict)

    for left, right in combinations(nano_bots, 2):
        distance = abs(left.center - right.center)
        distance_map[left.uid][right.uid] = distance
        distance_map[right.uid][left.uid] = distance

    return distance_map


if __name__ == "__main__":
    main("../test.txt")
    main("../test_position.txt")
    main("../input.txt")
