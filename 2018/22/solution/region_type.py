from tools import Tool


class RegionType:
    identifier: str | None = None
    remainder: int | None = None
    risk_level: int | None = None
    allowed_gear: set[Tool] | None = None

    region_lookup: dict[int, type[RegionType]] = {}

    def __init_subclass__(cls, **kwargs) -> None:
        if cls.identifier is None:
            raise ValueError("Must set 'residual'")

        if cls.risk_level is None:
            raise ValueError("Must set 'risk_level'")

        if cls.allowed_gear is None:
            raise ValueError("Must set 'allowed_gear'")

        if cls.remainder is not None:
            RegionType.region_lookup[cls.remainder] = cls

        super().__init_subclass__()


class RockyRegion(RegionType):
    identifier = "."
    remainder = 0
    risk_level = 0
    allowed_gear = {Tool.CLIMBING_GEAR, Tool.TORCH}


class WetRegion(RegionType):
    identifier = "="
    remainder = 1
    risk_level = 1
    allowed_gear = {Tool.CLIMBING_GEAR, Tool.NEITHER}


class NarrowRegion(RegionType):
    identifier = "|"
    remainder = 2
    risk_level = 2
    allowed_gear = {Tool.TORCH, Tool.NEITHER}


class MouthRegion(RegionType):
    risk_level = 0
    identifier = "M"
    allowed_gear = {Tool.TORCH}


class TargetRegion(RockyRegion):
    risk_level = 0
    identifier = "T"
