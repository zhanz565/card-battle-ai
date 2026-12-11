"""Week 2: random baseline. (下周写)"""
from __future__ import annotations

from card_battle.env.combat import Action
from card_battle.env.state import CombatState

from .base import Agent


class RandomAgent(Agent):
    name = "random"

    def __init__(self, seed: int | None = None):
        # TODO(week2): 自己的 random.Random(seed)，不要和 state.rng 共用（为什么？想一想）
        raise NotImplementedError

    def choose_action(self, state: CombatState) -> Action:
        # TODO(week2): 从 legal_actions(state) 里随机选一个
        raise NotImplementedError


# TODO(week2): GreedyAgent —— 比如：有能量就优先打伤害最高的牌 / 敌人要打你时优先防御
# TODO(week3-4): MCTSAgent —— 用 state.clone() + step() 做模拟
