"""Game state: plain data, no rules.

规则(rules)不放在这里，放在 combat.py / effects.py。
这里只描述"现在局面是什么样"。这样 agent 和 MCTS 可以随便复制、模拟状态。
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field


@dataclass
class Player:
    hp: int
    max_hp: int
    block: int = 0
    power: int = 0          # 每张攻击牌额外 +power 伤害
    energy: int = 0
    max_energy: int = 3


@dataclass
class Enemy:
    name: str
    hp: int
    max_hp: int
    intent_cycle: list[dict]   # 从 enemies.json 读进来的意图列表，按顺序循环
    block: int = 0
    power: int = 0
    intent_index: int = 0      # 当前意图 = intent_cycle[intent_index]

    @property
    def intent(self) -> dict:
        """The move the enemy will do at the end of this player turn."""
        return self.intent_cycle[self.intent_index]


@dataclass
class CombatState:
    player: Player
    enemy: Enemy
    draw_pile: list[str] = field(default_factory=list)     # card ids, e.g. "slash"
    hand: list[str] = field(default_factory=list)
    discard_pile: list[str] = field(default_factory=list)
    turn: int = 1
    rng: random.Random = field(default_factory=random.Random)

    def is_over(self) -> bool:
        """True if someone is dead."""
        # TODO(week1): 玩家或敌人 hp <= 0 时返回 True
        raise NotImplementedError

    def player_won(self) -> bool:
        # TODO(week1): 敌人死了并且玩家还活着
        raise NotImplementedError

    def clone(self) -> "CombatState":
        """Return a fully independent copy (改 copy 不能影响原来的 state)。

        week3-4 的 MCTS 会大量调用它：复制当前局面 -> 在副本上随便模拟 -> 丢掉。
        Hint: copy.deepcopy 最简单，也会把 rng 的内部状态一起复制（这很重要：
        同一个 seed 的副本应该抽到同样的牌）。以后嫌慢再手写。
        """
        # TODO(week1)
        raise NotImplementedError
