"""Effect engine: 把 JSON 里的一个 effect 应用到 state 上。

一张牌 = 若干 effect。敌人的意图也是若干 effect。所以玩家和敌人共用这一个函数。

source   = 使用效果的一方 (Player 或 Enemy)
opponent = 对面那一方
  - 攻击类效果 ("damage") 打 opponent
  - 自身类效果 ("block", "gain_power") 加给 source

例:
  玩家打 Slash:  apply_effect({"type": "damage", "amount": 7}, source=player, opponent=enemy)
  玩家打 Brace:  apply_effect({"type": "block",  "amount": 6}, source=player, opponent=enemy)
  敌人 Smash:    apply_effect({"type": "damage", "amount": 10}, source=enemy, opponent=player)
"""
from __future__ import annotations

from .state import Enemy, Player

Unit = Player | Enemy


def deal_damage(attacker: Unit, defender: Unit, base: int) -> int:
    """Deal (base + attacker.power) damage. Block absorbs damage first.

    Returns the HP actually lost by the defender.

    例: defender.block=5,  伤害 8 -> block 变 0, hp -3, 返回 3
        defender.block=10, 伤害 8 -> block 变 2, hp 不变, 返回 0
    """
    # TODO(week1)
    raise NotImplementedError


def apply_effect(effect: dict, source: Unit, opponent: Unit) -> None:
    """Dispatch on effect["type"].

    需要支持:
      "damage"      -> deal_damage(source, opponent, amount)
      "block"       -> source.block += amount
      "gain_power"  -> source.power += amount
    未知 type 请 raise ValueError（以后加新牌忘了实现时能马上发现）。

    Tip: 以后效果多了可以改成 dict 注册表 {"damage": fn, ...}，现在 if/elif 就够。
    """
    # TODO(week1)
    raise NotImplementedError
