"""Week 2: run N seeded games with an agent and report stats.

用法 (写完后):  python -m card_battle.experiments.run --agent random --games 1000
"""
from __future__ import annotations

from dataclasses import dataclass

from card_battle.agents.base import Agent
from card_battle.env.combat import new_combat, step


@dataclass
class GameResult:
    seed: int
    won: bool
    hp_lost: int
    turns: int
    avg_decision_ms: float


def play_game(agent: Agent, seed: int) -> GameResult:
    """Play one combat to the end. 已写好，week1 写完 env 就能用。"""
    import time

    state = new_combat(seed)
    start_hp = state.player.hp
    times = []
    while not state.is_over():
        t0 = time.perf_counter()
        action = agent.choose_action(state)
        times.append((time.perf_counter() - t0) * 1000)
        step(state, action)
    return GameResult(
        seed=seed,
        won=state.player_won(),
        hp_lost=start_hp - max(state.player.hp, 0),
        turns=state.turn,
        avg_decision_ms=sum(times) / len(times) if times else 0.0,
    )


def run(agent: Agent, n_games: int, first_seed: int = 0) -> list[GameResult]:
    """Seeds first_seed .. first_seed+n-1，所以不同 agent 打的是完全相同的牌序（公平对比）。"""
    # TODO(week2)
    raise NotImplementedError


def summarize(results: list[GameResult]) -> dict:
    """Return win_rate, avg_hp_lost (只算赢的局?还是全部? 自己决定并写在 README), avg_turns, avg_decision_ms."""
    # TODO(week2)
    raise NotImplementedError


if __name__ == "__main__":
    # TODO(week2): argparse --agent --games --seed, 打印 summarize 结果
    raise SystemExit("week2 :)")
