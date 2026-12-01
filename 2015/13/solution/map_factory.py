import re

from happiness_map import HappinessMap


class HappinessMapFactory:
    @staticmethod
    def create(filename: str) -> HappinessMap:
        with open(filename) as f:
            happy_strings = [_.strip("\n") for _ in f.readlines()]

        happy = HappinessMap()

        for happy_string in happy_strings:
            left, right, happiness_change = HappinessMapFactory.deserialize(happy_string)
            happy.add_happiness_change(left=left, right=right, change=happiness_change)

        return happy

    @staticmethod
    def deserialize(content: str) -> tuple[str, str, int]:
        left_search = re.search(r"([A-Za-z]+) would", content)
        if left_search is None:
            raise ValueError(f"Invalid seating: {content}")

        left = left_search.group(1)

        right_search = re.search(r"to ([A-Za-z]+)", content)
        if right_search is None:
            raise ValueError(f"Invalid seating: {content}")

        right = right_search.group(1)

        change_sign = -1 if "lose" in content else 1
        change_search = re.search(r"(\d+)", content)
        if change_search is None:
            raise ValueError(f"Invalid seating: {content}")

        change_value = int(change_search.group(1))

        return left, right, change_sign * change_value

    @staticmethod
    def add_host(hostname: str, happiness_map: HappinessMap) -> None:
        current_people = set(happiness_map.people)
        for person in current_people:
            happiness_map.add_happiness_change(person, hostname, 0)
            happiness_map.add_happiness_change(hostname, person, 0)
