from typing import Self

from game_state_change import GameStateChange
from spell_type import SpellType


class BaseSpell:
    spell_type: SpellType

    cost: int
    _turns_active: int = 0
    _effect_on_cast: GameStateChange | None = None
    _effect_on_turn: GameStateChange | None = None
    _effect_on_end: GameStateChange | None = None


    def __init__(self, turns_left: int | None = None) -> None:
        self._turns_left = turns_left or self._turns_active

    @property
    def turns_left(self) -> int:
        return self._turns_left

    def advance_turn(self) -> None:
        self._turns_left -= 1

    @property
    def effect_on_cast(self) -> GameStateChange | None:
        return self._effect_on_cast

    @property
    def effect_on_turn(self) -> GameStateChange | None:
        return self._effect_on_turn

    @property
    def effect_on_end(self) -> GameStateChange | None:
        return self._effect_on_end

    def copy(self) -> Self:
        return self.__class__(self.turns_left)
