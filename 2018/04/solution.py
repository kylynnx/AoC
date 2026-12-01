import re
from collections import defaultdict
from datetime import datetime, timedelta, date
from functools import cmp_to_key


LogLineT = tuple[int, str]
LogT = dict[date, list[LogLineT]]
GuardLineT = tuple[int, int]
GuardT = dict[int, list[GuardLineT]]


def main(filename: str) -> None:
    logs = deserialize_logs(filename)
    guards = get_guards_from_logs(logs)

    sleeping_minutes = {
        guard_id: sum(end - start for start, end in sleeping_times)
        for guard_id, sleeping_times in guards.items()
    }
    most_asleep_guard = [
        guard_id for guard_id, minutes_asleep in sleeping_minutes.items()
        if minutes_asleep == max(sleeping_minutes.values())
    ][0]

    optimal_minute = get_optimal_minute(guards[most_asleep_guard])

    print(f"Guard #{most_asleep_guard} is most asleep. The minute they most regularly sleep is {optimal_minute}.")
    print(f"This combines to {most_asleep_guard * optimal_minute}.")

    count, guard_id, minute = get_guard_minute_frequency(guards)
    print(f"Guard #{guard_id} sleeps minute {minute} {count} times.")
    print(f"Resulting in {guard_id * minute}.")


def deserialize_date(dd: str) -> datetime:
    deserialized = datetime.strptime(dd, "[%Y-%m-%d %H:%M")

    if deserialized.hour == 23:
        deserialized += timedelta(minutes=60 - deserialized.minute)

    return deserialized


def log_compare(left: LogLineT, right: LogLineT) -> int:
    min_left, log_left = left
    min_right, log_right = right

    if min_left != min_right:
        return min_left - min_right

    return ord(log_left[0]) - ord(log_right[0])


def deserialize_logs(filename: str) -> LogT:
    with open(filename, "r") as f:
        lines = [_.strip() for _ in f.readlines()]

    logs: list[tuple[datetime, str]] = []

    for line in lines:
        dd, log = line.split("] ")
        logs.append((deserialize_date(dd), log))

    logs.sort(key=lambda x: x[0])
    logs_by_day = defaultdict(list)

    for dd, log in logs:
        logs_by_day[dd.date()].append((dd.minute, log))

    return logs_by_day


def get_guards_from_logs(logs: LogT) -> GuardT:
    guards = defaultdict(list)

    for dd, entries in logs.items():
        entries = sorted(entries, key=cmp_to_key(log_compare))
        minute, shift_begin = entries[0]

        re_match = re.match(r"Guard #(\d+) begins shift", shift_begin)

        if re_match is None:
            raise ValueError("Invalid log entry")

        guard_id = int(re_match.group(1))

        sleep_cycle = entries[1:]
        start = 0
        while start < len(sleep_cycle) - 1:
            falls_asleep, _ = sleep_cycle[start]
            wakes_up, _ = sleep_cycle[start + 1]
            guards[guard_id].append(
                (int(falls_asleep), int(wakes_up))
            )
            start += 2

    return guards


def get_optimal_minute(sleeping_minutes: list[GuardLineT]) -> int:
    minutes = defaultdict(int)

    for start, end in sleeping_minutes:
        for minute in range(start, end):
            minutes[minute] += 1

    max_count = max(minutes.values())
    optimal_minute = [_ for _, count in minutes.items() if count == max_count][0]

    return optimal_minute


def get_guard_minute_frequency(sleeping_minutes: GuardT) -> tuple[int, int, int]:
    sleeping_frequencies = dict()
    most_asleep_minute_per_guard = []

    for guard_id, sleeping_cycle in sleeping_minutes.items():
        sleeping_frequencies[guard_id] = defaultdict(int)

        for start, end in sleeping_cycle:
            for minute in range(start, end):
                sleeping_frequencies[guard_id][minute] += 1

        most_asleep_minute_count = max(sleeping_frequencies[guard_id].values())
        most_asleep_minute = [
            _ for _, count in sleeping_frequencies[guard_id].items() if count == most_asleep_minute_count
        ][0]

        most_asleep_minute_per_guard.append((most_asleep_minute_count, most_asleep_minute, guard_id))

    most_asleep_minute_per_guard.sort(reverse=True)

    return most_asleep_minute_per_guard[0]


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
