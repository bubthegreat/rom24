# Armor, weight and level costs a pack may change — design

Approved by the owner on 2026-12-12 ("Yes get it done").

## Intent

KBK's gear and levels run under stock's rules today, so its numbers are out of
scale. The owner wants a pack to be able to change these rules, and the KBK
pack to use that to run KBK's own rules. Stock play must not change.

## Goals

- New engine decisions (rom24.hooks), each with stock's rule as its body:
  1. `armor_cut(victim, dam, dam_type) -> int`: the damage left after armor.
     Stock: `dam`. Asked at the top of `fight.damage`.
  2. `swing_missed(ch, victim, dt, dam_type, skill) -> bool`: whether a blow
     misses. Stock: the thac0 roll of `fight.one_hit`, moved as it is.
  3. `armor_times(slot) -> int`: how many times an armor's value counts in a
     wear slot. Stock: `Items.apply_ac`'s table.
  4. `exp_for_level(ch, level) -> int`: the experience at which a player
     reaches `level`. Stock: `exp_per_level(points) * level`. Used wherever
     the engine and core reckon a level's experience: leveling, the prompt,
     `score`, `worth`, `gain`, `advance`, creation's start, and a death's loss.
     Creation's "Experience per level" line stays stock's.
  5. `carry_count(ch)`, `carry_weight(ch)`, `wield_weight(ch) -> int`: the
     ordinary limits. The immortal and pet cases stay in the engine.
- The KBK pack answers all of them with KBK's C (Tartarus 1.0):
  - armor cuts damage, `calculate_ac_redux` (fight.c 1414-1431), in C's
    single-precision float, applied as `dam -= dam * redux` (fight.c 1446-1463);
  - no blow misses by a roll (`one_hit_new` has none);
  - rings count once (handler.c 2076-2117);
  - a level costs `1500 + race xpadd + class xpadd`, 8% more per level
    (skills.c 411-421); one reaches level L at `epl(L-1) * (L-1)`
    (update.c 105-106);
  - carry limits `21 + level / 8 + dex carry` and `21 + level * 8 + str carry`,
    weapon limit `str wield` (handler.c 1063-1086, act_obj.c 4535; KBK's
    str_app and dex_app columns in const.c).

## Non-goals

- KBK's armor display in `score` (percent), its coin weight, its damage
  function, its strapped slot, KBK's starting experience of 0 for stock's
  races beyond what `exp_for_level(ch, 1)` gives.

## Approaches

1. **Decisions in rom24.hooks (picked).** The mechanism packs already use; one
   file answers; the stock body keeps stock play.
2. A rules object a pack subclasses. A second way to do what hooks do: no.
3. Settings (multipliers). Cannot say KBK's formulas: no.

## Checks

- KBK's rules equal KBK's C, compiled, over a wide range (armor cut, level
  cost for every race, class and level).
- The 61 stock sweeps pass with only core on.

## Left to the builder

Names of tests, where each KBK answer lives (`hooks/armor.py`,
`hooks/experience.py`, `hooks/weight.py`).
