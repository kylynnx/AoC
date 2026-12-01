import re

from nano_bot import NanoBot
from position import Position


class NanoBotFactory:
    def __init__(self) -> None:
        self.produced_units = 0

    def build_bot(self, specification: str) -> NanoBot:
        re_match = re.match(r"pos=<(-?\d+),(-?\d+),(-?\d+)>, r=(\d+)$", specification)

        if re_match is None:
            raise ValueError("Invalid specification")

        position = Position(x=int(re_match.group(1)), y=int(re_match.group(2)), z=int(re_match.group(3)))
        signal_radius = int(re_match.group(4))

        nano_bot = NanoBot(uid=self.produced_units, center=position, signal_radius=signal_radius)

        self.produced_units += 1

        return nano_bot
