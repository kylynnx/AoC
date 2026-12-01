def main(filename: str) -> None:
    with open(filename) as f:
        data = [int(_) for _ in f.read().split(" ")]

    metadata, value, _ = build_tree(data)
    print(f"The sum of all metadata entries is {metadata}.")
    print(f"The value of the root node is {value}.")


def build_tree(data: list[int]) -> tuple[int, int, list[int]]:
    metadata = 0
    children, metadata_count = data[:2]
    remaining = data[2:]
    child_values = []

    for _ in range(children):
        child_metadata, child_value, remaining = build_tree(remaining)
        metadata += child_metadata
        child_values.append(child_value)

    metadata_entries = remaining[:metadata_count]
    metadata += sum(metadata_entries)
    remaining = remaining[metadata_count:]

    if children == 0:
        value = sum(metadata_entries)
    else:
        value = sum(child_values[idx - 1] for idx in metadata_entries if 0 <= idx - 1 <= len(child_values) - 1)

    return metadata, value, remaining


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
