"""Terminal player: 打印局面，让你输入数字选动作。Week 1 用它手动玩。"""
from __future__ import annotations

from card_battle.env.combat import CARDS, Action, legal_actions
from card_battle.env.state import CombatState

from .base import Agent


def render(state: CombatState) -> str:
    """Return a text view of the state. 已给一个简单版本，想改漂亮随便改。"""
    p, e = state.player, state.enemy
    intent = e.intent
    lines = [
        f"===== Turn {state.turn} =====",
        f"{e.name}: HP {e.hp}/{e.max_hp}  Block {e.block}  Power {e.power}",
        f"  Intent: {intent['name']} {intent['effects']}",
        f"You: HP {p.hp}/{p.max_hp}  Block {p.block}  Power {p.power}  Energy {p.energy}/{p.max_energy}",
        f"Draw {len(state.draw_pile)} | Discard {len(state.discard_pile)}",
    ]
    return "\n".join(lines)


def describe(state: CombatState, action: Action) -> str:
    if action.kind == "end":
        return "End turn"
    card = CARDS[state.hand[action.card_index]]
    return f"{card.name} ({card.cost}) - {card.text}"


class HumanAgent(Agent):
    name = "human"

    def choose_action(self, state: CombatState) -> Action:
        print(render(state))
        actions = legal_actions(state)
        for i, a in enumerate(actions):
            print(f"  [{i}] {describe(state, a)}")
        while True:
            raw = input("> ").strip()
            if raw.isdigit() and int(raw) < len(actions):
                return actions[int(raw)]
            print("请输入上面的编号")
