"""KBK's combat, for all of the game (KBK fight.c): every damage the engine and
the spells deal is KBK's, and every round of a fight is KBK's. The code is the
pack's shared code, lib/fight.py; this file only answers the engine."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from rom24 import api, fight, game_utils, instance

if TYPE_CHECKING:
    from rom24.living import Living


@api.hook(api.hooks.deal_damage)
def deal_damage(ch: Living, victim: Living, dam: int, dt: int | str, dam_type: int, show: bool) -> bool:
    """KBK fight.c damage: damage_newer, blockable, with KBK's message."""
    return bool(api.pack_module("kbk/lib/fight.py").damage(ch, victim, dam, dt, dam_type, show))


@api.hook(api.hooks.round_of_blows)
def round_of_blows(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c multi_hit, and mob_hit for a mob."""
    api.pack_module("kbk/lib/fight.py").multi_hit(ch, victim, dt)
    return True


@api.hook(api.hooks.affect_location)
def affect_location(ch: Living, location: int, modifier: int) -> bool | None:
    """KBK handler.c affect_modify 1344-1357: regeneration, the share of
    damage taken and dealt, the number of attacks, and size."""
    state = api.pack_module("kbk/lib/state.py")
    held = state.char(ch)
    if location == state.APPLY_REGENERATION:
        held.regen_rate += modifier
    elif location == state.APPLY_DAM_MOD:
        held.dam_mod += modifier
    elif location == state.APPLY_ATTACK_MOD:
        held.num_attacks += modifier
    elif location == state.APPLY_ENHANCED_MOD:
        held.enhanced_dam_mod += modifier
    elif location == state.APPLY_SIZE:
        ch.size += modifier
    else:
        return None
    return True


@api.hook(api.hooks.pulse)
def regenerate(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """KBK fight.c violence_update 119-221: at each round, the regeneration
    skill heals a player a little, and a regen_rate heals (or hurts) anyone.
    KBK does it for each one just before its blows; here, after the round.
    Wounds of fire and acid (noregen_dam) the skill does not heal."""
    if kind != "violence":
        return
    state = api.pack_module("kbk/lib/state.py")
    for number in fight._char_list_ids():
        ch = instance.characters.get(number)
        if ch is None:
            continue
        held = state.char(ch)
        if ch.is_pc:
            regen = state.skill(ch, "regeneration")
            to_heal = ch.max_hit - ch.hit
            if (
                game_utils.number_percent() <= ch.level * 2
                and ch.hit < ch.max_hit
                and held.noregen_dam < to_heal
                and game_utils.number_percent() < regen
            ):
                if game_utils.number_percent() < 3:
                    state.improve(ch, "regeneration", True, 4)
                ch.hit += game_utils.number_range(1, 3)
        rate = held.regen_rate
        if rate > 0:
            regen = game_utils.number_range(1, rate)
            ch.hit = min(ch.hit + regen, ch.max_hit)
            ch.mana = min(ch.mana + game_utils.c_div(regen, 2), ch.max_mana)
            ch.move = min(ch.move + game_utils.c_div(regen, 2), ch.max_move)
        elif rate < 0:
            regen = game_utils.number_range(rate, -1)
            ch.hit = max(ch.hit + regen, 0)
            ch.mana = max(ch.mana + game_utils.c_div(regen, 2), 0)
            ch.move = max(ch.move + game_utils.c_div(regen, 2), 0)
