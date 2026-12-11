"""Load card / enemy definitions from JSON (data-driven: 加新牌只改 JSON，不改代码)。"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


@dataclass(frozen=True)
class Card:
    id: str
    name: str
    cost: int
    target: str          # "enemy" or "self"
    effects: tuple       # tuple of effect dicts, e.g. ({"type": "damage", "amount": 7},)
    text: str = ""


def load_cards(path: Path = DATA_DIR / "cards.json") -> dict[str, Card]:
    """Return {card_id: Card}. 这个已经写好了，可以直接用。"""
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    return {
        cid: Card(id=cid, name=c["name"], cost=c["cost"], target=c["target"],
                  effects=tuple(c["effects"]), text=c.get("text", ""))
        for cid, c in raw.items()
    }


def load_enemies(path: Path = DATA_DIR / "enemies.json") -> dict[str, dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)
