from collections import defaultdict
from enum import Enum

from point import Point


class WaterState(Enum):
    FLOWING = "|"
    RESTING = "~"
    SAND = "."
    CLAY = "#"
    FLOWING_OUT_OF_BOUND = "v"


type OptionalWaterState = WaterState | None


class State:
    def __init__(self, position: Point, state: WaterState, left: OptionalWaterState = None, right: OptionalWaterState = None, bottom: OptionalWaterState = None) -> None:
        self.position = position
        self.state = state
        self.left = left
        self.right = right
        self.bottom = bottom

    def __repr__(self) -> str:
        return f"({repr(self.position)}: {self.state.name})"


class StateDict(defaultdict):
    def __missing__(self, key: Point) -> State:
        obj = State(position=key, state=WaterState.SAND)
        self[key] = obj
        return obj
