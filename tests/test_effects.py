import pytest

from card_battle.env.effects import apply_effect, deal_damage
from card_battle.env.state import Enemy, Player


def make_pair():
    return Player(hp=60, max_hp=60), Enemy(name="Dummy", hp=40, max_hp=40, intent_cycle=[])


def test_damage_no_block():
    p, e = make_pair()
    assert deal_damage(p, e, 7) == 7
    assert e.hp == 33


def test_block_absorbs_partially():
    p, e = make_pair()
    e.block = 5
    assert deal_damage(p, e, 8) == 3
    assert (e.hp, e.block) == (37, 0)


def test_block_absorbs_fully():
    p, e = make_pair()
    e.block = 10
    assert deal_damage(p, e, 8) == 0
    assert (e.hp, e.block) == (40, 2)


def test_power_adds_damage():
    p, e = make_pair()
    p.power = 2
    deal_damage(p, e, 7)
    assert e.hp == 31


def test_apply_effect_types():
    p, e = make_pair()
    apply_effect({"type": "block", "amount": 6}, source=p, opponent=e)
    apply_effect({"type": "gain_power", "amount": 2}, source=p, opponent=e)
    apply_effect({"type": "damage", "amount": 5}, source=p, opponent=e)
    assert (p.block, p.power) == (6, 2)
    assert e.hp == 33


def test_unknown_effect_raises():
    p, e = make_pair()
    with pytest.raises(ValueError):
        apply_effect({"type": "teleport", "amount": 1}, source=p, opponent=e)
