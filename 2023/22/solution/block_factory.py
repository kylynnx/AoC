import re

from block import Block
from block_base import BlockBase


class BlockFactory:
    @staticmethod
    def produce(block_string: str) -> Block:
        block_match = re.match(r"(\d{1,4}),(\d{1,4}),(\d{1,4})~(\d{1,4}),(\d{1,4}),(\d{1,4})", block_string)

        if block_match is None:
            raise ValueError("Invalid block string")

        start_x = int(block_match.group(1))
        start_y = int(block_match.group(2))
        height = int(block_match.group(3))

        end_x = int(block_match.group(4))
        end_y = int(block_match.group(5))
        length = int(block_match.group(6)) - height + 1

        return Block(
            base=BlockBase(
                start_x=start_x, end_x=end_x,
                start_y=start_y, end_y=end_y
            ),
            height=height,
            length=length
        )
