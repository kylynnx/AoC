from block_collection import BlockCollection


def main(filename: str) -> None:
    block_collection = BlockCollection(filename)
    print(f"{block_collection.removable_blocks} blocks are safe to disintegrate.")
    print(f"The largest chain reaction makes {block_collection.falling_blocks} blocks fall.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
