import re


class Reindeer:
    def __init__(self, reindeer_string: str) -> None:
        match = re.match(
            r"([a-zA-z]+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds.",
            reindeer_string
        )

        if match is None:
            raise ValueError("Invalid reindeer string")

        self._name = match.group(1)
        self._velocity = int(match.group(2))
        self._fly_time = int(match.group(3))
        self._rest_time = int(match.group(4))

    @property
    def name(self) -> str:
        return self._name

    def get_distance_in_time(self, seconds: int) -> int:
        full_cycles = seconds // (self._fly_time + self._rest_time)

        distance = self._fly_time * self._velocity * full_cycles

        remaining_seconds = seconds - full_cycles * (self._fly_time + self._rest_time)

        distance += min(remaining_seconds, self._fly_time) * self._velocity

        return distance


def main(filename: str, race_time: int) -> None:
    reindeers = {}
    with open(filename) as f:
        for line in f.readlines():
            _rr = Reindeer(line)
            reindeers[_rr.name] = _rr

    distances = {_.name: _.get_distance_in_time(race_time) for _ in reindeers.values()}
    reindeer_distance_lookup = {v:k for k, v in distances.items()}
    max_distance = max(distances.values())
    farthest_reindeer = reindeer_distance_lookup[max_distance]
    print(f"{farthest_reindeer} wins the race. They traveled {max_distance}km.")

    reindeer_points = {_: 0 for _ in reindeers}
    for timestamp in range(1, race_time + 1):
        distances = {}
        for name, reindeer in reindeers.items():
            distances[name] = reindeer.get_distance_in_time(timestamp)
        max_distance = max(distances.values())
        for name in reindeer_points:
            if distances[name] == max_distance:
                reindeer_points[name] += 1

    max_points = max(reindeer_points.values())
    reindeer_point_lookup = {v:k for k, v in reindeer_points.items()}
    point_winner = reindeer_point_lookup[max_points]
    print(f"{point_winner} is the winner by points. They scored {max_points} points.")


if __name__ == "__main__":
    main("test.txt", race_time=1000)
    main("input.txt", race_time=2503)
