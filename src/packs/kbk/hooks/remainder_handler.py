"""KBK handler.c's rules that no other part had (part remainder): who and what
one sees, how a name matches, a mob's trust, a weapon's skill, how many
things and how much weight one carries, a room's light, the room's entry
progs at every arrival, and what goes and stays when one leaves the game.
Each answers one of the engine's decisions (rom24.hooks); stock's rule is
the body there."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_ch, handler_game, instance, merc, prog_triggers
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, PlrFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

MOB_VNUM_ENFORCER_G = 4521  # KBK merc.h 872
WEAR_BRAND = "brand"  # KBK's tattoo slot (flags/progs2_wear_slots.py)
# KBK handler.c get_weapon_sn 555-596: the classes with a skill of their own.
WEAPON_SKILLS = ("sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm", "staff")


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _is_elementalist(ch: Living) -> bool:
    """KBK ``ch->class == CLASS_ELEMENTALIST``. A mob's class is 0, the warrior."""
    return ch.is_pc and ch.guild is not None and ch.guild.name == "elementalist"


@api.hook(api.hooks.put_on)
def worn_now(ch: Living, obj: Items, slot: str) -> None:
    """KBK handler.c equip_char 2210-2272, in its order: the pieces of a set
    count (commands/cabals_queststore.py check_set_item), then the flags of
    the affects tell the wearer (lib/remainder_helpers.py equip_lines)."""
    api.pack_module("kbk/commands/cabals_queststore.py").check_set_item(ch, obj, True)
    api.pack_module("kbk/lib/remainder_helpers.py").equip_lines(ch, obj)


@api.hook(api.hooks.taken_off)
def worn_no_more(ch: Living, obj: Items, slot: str) -> None:
    """KBK handler.c unequip_char 2310-2391: the set's count, then the end
    of each flag (lib/remainder_helpers.py unequip_lines)."""
    api.pack_module("kbk/commands/cabals_queststore.py").check_set_item(ch, obj, False)
    api.pack_module("kbk/lib/remainder_helpers.py").unequip_lines(ch, obj)


@api.hook(api.hooks.sees)
def sees(ch: Living, victim: Living) -> bool:
    """KBK handler.c can_see 3102-3167. KBK has no sneaking roll (stock's
    AFF_SNEAK test is gone), hiding works in a fight too, and the dark is
    asked last, after a mob already sees. Earthfade, duo dimension,
    camouflage, the veil of the opaque and forest blending hide one; acute
    vision and awareness see through some. One who has just died
    (pc_data death_status) sees all in KBK: the pack keeps no such state."""
    state = _state()
    if ch is victim:
        return True
    if state.cabal_outer_guard(ch) and not ch.desc:
        return True
    if ch.trust < victim.invis_level:
        return False
    if ch.trust < victim.incog_level and ch.in_room != victim.in_room:
        return False
    if (ch.is_pc and ch.act & PlrFlag.HOLYLIGHT) or (ch.is_npc() and ch.is_immortal()):
        return True
    if ch.is_affected(AffectFlag.BLIND):
        return False
    if victim.is_affected("earthfade") and (not ch.is_affected("acute vision") or not _is_elementalist(ch)):
        return False
    if victim.is_affected("duo dimension"):
        return False
    if ch.is_npc() and cast("Npc", ch).vnum == MOB_VNUM_ENFORCER_G:  # Npc: is_npc() first
        # KBK tests bit bb of act: a player's PLR_CRIMINAL, a mob's ACT_GAIN.
        wanted = state.flag(PlrFlag, "criminal") if victim.is_pc else ActFlag.GAIN
        if victim.act & wanted:
            return True
    if victim.is_affected(AffectFlag.INVISIBLE) and not ch.is_affected(AffectFlag.DETECT_INVIS):
        return False
    if (victim.is_affected(AffectFlag.HIDE) and not ch.is_affected(AffectFlag.DETECT_HIDDEN)) or (
        victim.fighting is None
        and victim.get_skill("veil of the opaque") == 100
        and ch.get_skill("veil of the opaque") < 100
    ):
        return False
    if victim.is_affected(state.flag(AffectFlag, "camouflage")) and not ch.is_affected("acute vision"):
        return False
    if victim.is_affected("forest blending") and not ch.is_affected("awareness"):
        blend = game_utils.c_div(victim.get_skill("forest blending"), 2)
        blend += victim.level * 2
        blend -= ch.level * 2
        blend = min(blend, 70)
        if game_utils.number_percent() < blend:
            return False
    if ch.is_npc():
        return True
    if ch.in_room.is_dark() and not ch.is_affected(AffectFlag.INFRARED):  # ty: ignore[missing-union-attribute] a viewer in no room raises AttributeError, as KBK's room_is_dark(NULL) crashes
        return False
    return True


@api.hook(api.hooks.sees_object)
def sees_object(ch: Living, item: Items) -> bool:
    """KBK handler.c can_see_obj 3172-3197: an immortal sees what only the
    dead see (vis_death), and the dark hides an object from one without
    infravision (stock: dark vision)."""
    if ch.is_pc and ch.act & PlrFlag.HOLYLIGHT:
        return True
    if item.extra_flags & ExtraFlag.VIS_DEATH and not ch.is_immortal():
        return False
    if ch.is_affected(AffectFlag.BLIND) and item.item_type != merc.ITEM_POTION:
        return False
    if item.item_type == merc.ITEM_LIGHT and item.value[2] != 0:
        return True
    if item.extra_flags & ExtraFlag.INVIS and not ch.is_affected(AffectFlag.DETECT_INVIS):
        return False
    if item.extra_flags & ExtraFlag.GLOW:
        return True
    if ch.in_room.is_dark() and not ch.is_affected(AffectFlag.INFRARED):  # ty: ignore[missing-union-attribute] as in sees
        return False
    return True


@api.hook(api.hooks.name_matches)
def name_matches(text: str, namelist: str) -> bool:
    """KBK handler.c is_name 1114-1151: the whole text starts one of the
    names, or each of its words IS one of them ("lo" and "long sword" find
    "long sword", but "long sw" does not; stock: each word starts one)."""
    whole = text.lower()
    rest = text
    while True:
        rest, part = game_utils.read_word(rest)
        if not part:
            return True
        names = namelist
        while True:
            names, name = game_utils.read_word(names)
            if not name:
                return False
            if name.startswith(whole):
                return True
            if name == part:
                break


@api.hook(api.hooks.mob_trust)
def mob_trust(mob: Living) -> int:
    """KBK handler.c get_trust 980-993: a mob above LEVEL_HERO trusts as a
    hero (stock: a hero or more as LEVEL_HERO - 1)."""
    return merc.LEVEL_HERO if mob.level > merc.LEVEL_HERO else mob.level


@api.hook(api.hooks.weapon_skill)
def weapon_skill(weapon: Items) -> str:
    """KBK handler.c get_weapon_sn 555-596: a spear by the spear skill and a
    staff by the staff skill (stock: its staff is the spear). Anything else
    is exotic."""
    kind = weapon.value[0]
    return kind if kind in WEAPON_SKILLS else ""


@api.hook(api.hooks.object_count)
def object_count(item: Items) -> int:
    """KBK handler.c get_obj_number 2380-2390: a container counts as one
    thing; a brand, money, a gem and jewelry as none."""
    if item.equipped_to == WEAR_BRAND or item.item_type in (merc.ITEM_MONEY, merc.ITEM_GEM, merc.ITEM_JEWELRY):
        return 0
    return 1


@api.hook(api.hooks.contents_counted)
def contents_counted(container: Items) -> bool:
    """KBK handler.c get_obj_number and obj_to_obj 2172-2196: what a
    container holds is not counted."""
    return False


@api.hook(api.hooks.contents_weight_percent)
def contents_weight_percent(container: Items) -> int:
    """KBK handler.c get_obj_weight 2395-2405 and obj_to_obj: what a
    container holds weighs all it weighs (no WEIGHT_MULT)."""
    return 100


def _worn(ch: Living) -> list[Items]:
    """What ``ch`` wears, in the order it carries it (KBK's carrying list,
    wear_loc != WEAR_NONE). The second weapon is worn in KBK (WEAR_DUAL_WIELD);
    here it is carried (state.second_weapon)."""
    second = _state().second_weapon(ch)
    worn = []
    for number in ch.inventory:
        item = instance.items.get(number)
        if item is not None and (item.equipped_to or item is second):
            worn.append(item)
    return worn


@api.hook(api.hooks.room_light)
def room_light(ch: Living, room: Room, arriving: bool) -> int:
    """KBK handler.c char_to_room 1902-1910 and char_from_room 1826-1834:
    each worn light (lit or not), glowing weapon and glowing thing gives 3;
    as one goes each takes 3, a light while the room has more than 2, a
    glowing thing while it has more than 0."""
    light = room.available_light
    for item in _worn(ch):
        glows = bool(item.extra_flags & ExtraFlag.GLOW)
        lit = item.item_type == merc.ITEM_LIGHT or (item.item_type == merc.ITEM_WEAPON and glows)
        if arriving:
            if lit or glows:
                light += 3
        elif lit and light > 2:
            light -= 3
        elif glows and light > 0:
            light -= 3
    return light


@api.hook(api.hooks.walk_runs_entry_progs)
def walk_runs_entry_progs(ch: Living, room: Room) -> bool:
    """KBK runs a room's entry prog at every arrival (entered_room below),
    not at a walk's end."""
    return False


@api.hook(api.hooks.entered_room)
def entry_prog(ch: Living, room: Room) -> None:
    """KBK handler.c char_to_room 2008-2009: the room's entry prog, whoever
    comes in, however: a walk, a recall, a spell, a summons, a login, a
    reset."""
    prog_triggers.fire_entry(room, ch)


@api.hook(api.hooks.followers_at_extract)
def followers_at_extract(ch: Living, pulled: bool) -> bool:
    """KBK handler.c extract_char 2661-2662: no pet is nuked. Pulled, KBK's
    die_follower (act_comm.c 2060-2098): a charmed or animated mob that
    follows one fades away and leaves the game; the others stop following.
    At a death the followers go in raw_kill (hooks/skills_fight_death.py)."""
    if not pulled:
        return True
    if ch.master:
        handler_ch.stop_follower(ch)
    ch.leader = None
    # KBK walks char_list, newest first (as the engine's die_follower).
    for fch in reversed(list(instance.characters.values())):
        if fch.instance_id not in instance.characters:
            continue  # gone with an earlier one
        if fch.is_npc() and (fch.is_affected("animate dead") or fch.is_affected(AffectFlag.CHARM)):
            if fch.master == ch.instance_id:
                fch.affected_by &= ~AffectFlag.CHARM
                fch.affect_strip("animate dead")
                handler_game.act("$n slowly fades away.", fch, None, None, merc.TO_ROOM)
                fch.extract(True)
        else:
            if fch.master == ch.instance_id:
                handler_ch.stop_follower(fch)
            if fch.leader == ch.instance_id:
                fch.leader = fch.instance_id
    return True


@api.hook(api.hooks.kept_at_extract)
def kept_at_extract(ch: Living, item: Items, pulled: bool) -> bool | None:
    """KBK handler.c extract_char 2669-2685: at a death a player keeps a
    brand, a fixed thing and what is its own (obj->owner); a mob keeps all.
    Pulled, all goes (what KBK leaves there free_char takes)."""
    if pulled:
        return None
    if ch.is_npc():
        return True
    if item.equipped_to == WEAR_BRAND or item.extra_flags & _state().flag(ExtraFlag, "fixed"):
        return True
    if item.owner and item.owner.lower() == _state().original_name(ch).lower():
        return True
    return None


@api.hook(api.hooks.equip_char)
def reset_equips(ch: Living, obj: Items, slot: str) -> bool:
    """KBK db.c reset_room 2546-2547: a reset's E is KBK's equip_char
    (lib/remainder_helpers.py): it zaps by KBK's alignment (past 0), and by
    the restrictions and the unholy bless."""
    api.pack_module("kbk/lib/remainder_helpers.py").equip_char(ch, obj, slot)
    return True
