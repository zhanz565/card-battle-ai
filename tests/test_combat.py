import pytest

from card_battle.env.combat import (HAND_SIZE, STARTING_DECK, Action, draw_cards, end_turn,
                                    legal_actions, new_combat, play_card, step)


def all_cards(state):
    return sorted(state.draw_pile + state.hand + state.discard_pile)


def test_new_combat_draws_hand():
    s = new_combat(seed=1)
    assert len(s.hand) == HAND_SIZE
    assert s.player.energy == 3
    assert all_cards(s) == sorted(STARTING_DECK)


def test_same_seed_same_hand():
    assert new_combat(seed=7).hand == new_combat(seed=7).hand


def test_legal_actions_respect_energy():
    s = new_combat(seed=1)
    assert len(legal_actions(s)) == HAND_SIZE + 1      # 5 cards (all cost 1) + end
    s.player.energy = 0
    assert legal_actions(s) == [Action.end()]


def test_play_slash_hits_enemy():
    s = new_combat(seed=1)
    s.hand = ["slash"]
    play_card(s, 0)
    assert s.enemy.hp == s.enemy.max_hp - 7
    assert s.player.energy == 2
    assert s.hand == [] and s.discard_pile[-1] == "slash"


def test_play_without_energy_raises():
    s = new_combat(seed=1)
    s.player.energy = 0
    with pytest.raises(ValueError):
        play_card(s, 0)


def test_draw_reshuffles_discard():
    s = new_combat(seed=1)
    s.discard_pile += s.draw_pile + s.hand
    s.draw_pile = []
    s.hand = []
    draw_cards(s, 3)
    assert len(s.hand) == 3
    assert all_cards(s) == sorted(STARTING_DECK)


def test_end_turn_enemy_attacks_through_block():
    s = new_combat(seed=1)
    s.hand = ["brace"]
    play_card(s, 0)                       # block 6
    first_intent_damage = s.enemy.intent_cycle[0]["effects"][0]["amount"]  # Smash 10
    end_turn(s)
    assert s.player.hp == 60 - (first_intent_damage - 6)
    assert s.turn == 2
    assert s.enemy.intent_index == 1
    assert s.player.block == 0            # cleared at start of new turn
    assert len(s.hand) == HAND_SIZE


def test_clone_is_independent():
    s = new_combat(seed=3)
    c = s.clone()
    step(c, Action.play(0))
    step(c, Action.end())
    assert s.turn == 1 and len(s.hand) == HAND_SIZE
    # same rng state -> both copies draw the same future cards
    a, b = s.clone(), s.clone()
    end_turn(a)
    end_turn(b)
    assert a.hand == b.hand


def test_full_game_terminates():
    s = new_combat(seed=0)
    for _ in range(1000):
        if s.is_over():
            break
        step(s, legal_actions(s)[0])      # always play first legal action
    assert s.is_over()
    assert legal_actions(s) == []
