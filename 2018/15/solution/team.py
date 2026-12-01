from enum import Enum


class Team(Enum):
    ELF = "E"
    GOBLIN = "G"

    @property
    def enemy(self) -> Team:
        match self:
            case Team.ELF:
                return Team.GOBLIN
            case _:
                return Team.ELF
