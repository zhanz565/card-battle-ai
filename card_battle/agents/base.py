"""Every agent implements choose_action(state) -> Action. That's the whole interface."""
from __future__ import annotations

from abc import ABC, abstractmethod

from card_battle.env.combat import Action
from card_battle.env.state import CombatState


class Agent(ABC):
    name = "base"

    @abstractmethod
    def choose_action(self, state: CombatState) -> Action:
        """Return one of legal_actions(state). 不要修改 state（要模拟就先 clone）。"""
