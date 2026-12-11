"""Week 1: play one combat in the terminal.

    python play.py            # random seed
    python play.py --seed 42  # reproducible
"""
import argparse

from card_battle.agents.human import HumanAgent
from card_battle.env.combat import new_combat, step


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    state = new_combat(args.seed)
    agent = HumanAgent()
    while not state.is_over():
        step(state, agent.choose_action(state))

    print("\nYou WIN!" if state.player_won() else "\nYou died.")
    print(f"HP left: {max(state.player.hp, 0)}  Turns: {state.turn}")


if __name__ == "__main__":
    main()
