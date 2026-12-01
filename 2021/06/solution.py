def main(filename: str) -> None:
    with open(filename) as f:
        timers = [int(_) for _ in f.read().strip().split(",")]

    added_lantern_fish = {}

    for timer in list(range(7)):
        added_lantern_fish[(timer, 80)] = determine_added_fish(timer=timer, days=80, added_fish=added_lantern_fish)

    total_fish = sum(added_lantern_fish[(_, 80)] for _ in timers)
    print(f"After 80 days there would be {total_fish} lantern fish.")

    for timer in list(range(7)):
        added_lantern_fish[(timer, 256)] = determine_added_fish(timer=timer, days=256, added_fish=added_lantern_fish)

    total_fish = sum(added_lantern_fish[(_, 256)] for _ in timers)
    print(f"After 256 days there would be {total_fish} lantern fish.")


def determine_added_fish(timer: int, days: int, added_fish: dict[tuple[int, int], int]) -> int:
    if (timer, days) in added_fish:
        return added_fish[(timer, days)]

    if days < 0:
        return 0

    if days < 7:
        added = 1 + int(timer < days)
        added_fish[(timer, days)] = added

        return added

    added = 1

    for new_fish in range((days - timer)// 7 + 1):
        added += determine_added_fish(timer=8, days=days - timer - 1 - 7 * new_fish, added_fish=added_fish)

    added_fish[(timer, days)] = added

    return added


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
