import time

from ground import Ground


def test(name: str, visualize: bool = False) -> bool:
    print(f"Test case '{name}' started.")
    with open(f"../tests/{name}.txt") as f:
        scans = [_.strip() for _ in f.readlines()]

    with open(f"../visualisations/{name}.txt") as f:
        data = f.read()

    expected_position_count = data.count("|") + data.count("~")

    ground = Ground(scans=scans)
    start = time.time()
    ground.simulate_flow()
    timing = time.time() - start
    reached_positions = ground.reachable_positions
    if visualize:
        ground.visualize()

    try:
         assert reached_positions == expected_position_count
         print(f"Test case '{name}' passed in {timing:.2e} seconds.", end="\n\n")
         return True
    except AssertionError:
        print(
            f"Test case '{name}' failed. Reached {reached_positions}, expected {expected_position_count}.", end="\n\n"
        )
        return False


if __name__ == "__main__":
    test_count = 0
    successes = 0

    test_cases = [
        # "empty",
        # "floor",
        # "bucket",
        # "bucket_edge",
        # "double_bucket",
        # "bucket_in_bucket",
        "double_bucket_in_bucket",
        # "test",
    ]

    for test_case in test_cases:
        test_count += 1
        successes += test(test_case, visualize=True)

    print(f"Summary: {successes} out of {test_count} tests passed")
