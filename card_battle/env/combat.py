"""Combat rules (the "env" layer).

Agent 只需要两个东西:
    legal_actions(state)  -> 现在能做哪些动作
    step(state, action)   -> 执行动作，原地修改 state

一回合的流程:
    start_player_turn: 清玩家 block, 回满能量, 抽 5 张
    玩家出若干张牌 (Action.play(i)) ...
    玩家结束回合 (Action.end()):
        手牌全部进弃牌堆
        敌人回合: 清敌人 block -> 执行 enemy.intent 的所有 effect -> intent_index 循环 +1
        turn += 1, 如果没人死 -> start_player_turn
"""
from __future__ import annotations

import random
from dataclasses import dataclass

from .cards import Card, load_cards, load_enemies
from .effects import apply_effect
from .state import CombatState, Enemy, Player

CARDS: dict[str, Card] = load_cards()
ENEMIES: dict[str, dict] = load_enemies()

STARTING_DECK = ["slash"] * 5 + ["brace"] * 4 + ["sharpen"]
HAND_SIZE = 5
PLAYER_MAX_HP = 60


@dataclass(frozen=True)
class Action:
    """kind = "play" (打出 hand[card_index]) 或 "end" (结束回合)."""
    kind: str
    card_index: int | None = None

    @staticmethod
    def play(i: int) -> "Action":
        return Action("play", i)

    @staticmethod
    def end() -> "Action":
        return Action("end")


# ---------------------------------------------------------------- setup (已写好)

def new_combat(seed: int | None = None, enemy_id: str = "moss_golem") -> CombatState:
    """Create a fresh combat, shuffle the deck with a seeded RNG, start turn 1.

    同一个 seed -> 同样的洗牌顺序 -> 实验可复现。
    """
    rng = random.Random(seed)
    e = ENEMIES[enemy_id]
    state = CombatState(
        player=Player(hp=PLAYER_MAX_HP, max_hp=PLAYER_MAX_HP),
        enemy=Enemy(name=e["name"], hp=e["max_hp"], max_hp=e["max_hp"],
                    intent_cycle=e["intent_cycle"]),
        draw_pile=list(STARTING_DECK),
        rng=rng,
    )
    state.rng.shuffle(state.draw_pile)
    start_player_turn(state)
    return state


# ---------------------------------------------------------------- 你来写 (week1)

def draw_cards(state: CombatState, n: int) -> None:
    """Move up to n cards from draw_pile to hand (从 draw_pile 末尾 pop)。

    如果 draw_pile 空了: 把 discard_pile 全部放回 draw_pile，用 state.rng.shuffle 洗牌，再继续抽。
    如果两个都空了: 停止。
    注意: 一定要用 state.rng，不要用 random.shuffle，否则 seed 就没用了。
    """
    # TODO(week1)
    raise NotImplementedError


def start_player_turn(state: CombatState) -> None:
    """player.block = 0, energy 回满, 抽 HAND_SIZE 张。"""
    # TODO(week1)
    raise NotImplementedError


def legal_actions(state: CombatState) -> list[Action]:
    """所有能打出的牌 (cost <= energy) + 结束回合。战斗结束时返回 []。

    例: hand = ["slash", "brace"], energy = 1  ->  [play(0), play(1), end()]
        energy = 0                              ->  [end()]
    """
    # TODO(week1)
    raise NotImplementedError


def play_card(state: CombatState, index: int) -> None:
    """打出 hand[index]: 扣能量 -> 对每个 effect 调用 apply_effect -> 牌进弃牌堆。

    非法 (index 越界 / 能量不够) 时 raise ValueError。
    """
    # TODO(week1)
    raise NotImplementedError


def end_turn(state: CombatState) -> None:
    """手牌进弃牌堆 -> 敌人回合 (见文件开头) -> 如果战斗没结束就开始下一个玩家回合。"""
    # TODO(week1)
    raise NotImplementedError


def step(state: CombatState, action: Action) -> None:
    """Apply an Action. 根据 action.kind 调 play_card 或 end_turn。"""
    # TODO(week1)
    raise NotImplementedError
