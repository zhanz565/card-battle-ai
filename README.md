# card-battle-ai

一个会玩卡牌肉鸽（deckbuilding roguelike）战斗的 AI。玩法受 *Slay the Spire* 这类游戏启发，但卡牌、敌人、数值全部原创。

An AI that plays an original deckbuilding card-battle game. Inspired by the genre, all cards / enemies / numbers are original.

## 架构 Architecture

```
env/          规则层：只管"游戏怎么运行"，不知道谁在玩
  state.py      CombatState / Player / Enemy（纯数据 + clone()）
  cards.py      从 JSON 读卡牌、敌人
  effects.py    效果引擎：damage / block / gain_power
  combat.py     new_combat, legal_actions, step
agents/       决策层：每个 agent 只实现 choose_action(state) -> Action
  human.py      终端手动玩（week 1）
  random_agent.py  random / greedy / MCTS（week 2+）
experiments/  实验层：跑 N 局固定 seed 的游戏，统计结果
data/         cards.json, enemies.json（加新牌只改 JSON）
tests/        pytest
play.py       python play.py --seed 42
```

设计原则 Design rules:
- **env 不依赖 agent**，agent 只通过 `legal_actions` / `step` 和 env 交互。
- **所有随机都走 `state.rng`**（seeded），同一个 seed 结果完全一样 → 实验可复现、agent 之间公平对比。
- **`state.clone()`** 返回完全独立的副本 → MCTS 可以在副本上模拟。

## 当前内容 Week 1 content

| Card | Cost | Effect |
|---|---|---|
| Slash | 1 | Deal 7 damage |
| Brace | 1 | Gain 6 Block |
| Sharpen | 1 | Gain 2 Power (attacks +2 dmg) |

起始牌组 5 Slash + 4 Brace + 1 Sharpen，HP 60，每回合 3 能量抽 5 张。

敌人 **Moss Golem**（75 HP），意图循环：Smash 14 伤害 → Harden 10 格挡 + 7 伤害 → Grow +3 Power。

## Roadmap

- [ ] **Week 1** — 实现 env，能在终端手动打完一局（`python play.py`），`pytest` 全绿
- [ ] **Week 2** — RandomAgent + GreedyAgent；`experiments/run.py` 每个 agent 跑 1000 局
- [ ] **Week 3–4** — MCTSAgent（用 `clone()` + `step()` 模拟），和 greedy 对比
- [ ] 之后（可选）— 更多卡牌/敌人、多场战斗、选牌奖励、学习型 agent

### Metrics 评价指标
- Win rate 胜率
- Avg HP lost 平均损失血量
- Decision time 每步决策耗时 (ms)
- Fixed-seed comparison：所有 agent 用同一组 seed（0..N-1），比较同一手牌下的表现
- Ablations：如 MCTS 的模拟次数 / rollout 策略对胜率的影响

## 开始 Getting started

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest            # 一开始全红，实现完 week 1 后应该全绿
python play.py --seed 42
```

## Week 1 写代码顺序 Suggested order

1. `env/state.py` — `is_over`, `player_won`, `clone`
2. `env/effects.py` — `deal_damage`, `apply_effect` → `pytest tests/test_effects.py`
3. `env/combat.py` — `draw_cards` → `start_player_turn` → `legal_actions` → `play_card` → `end_turn` → `step` → `pytest`
4. `python play.py` 手动打一局 🎮

搜 `TODO(week1)` 找到所有要写的地方。
