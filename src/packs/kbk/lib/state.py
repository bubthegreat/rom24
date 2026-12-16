"""KBK's state of a character and an affect, and the small lookups that KBK's
code uses everywhere. Shared code of the pack (README, "Shared code"): get it
with ``api.pack_module("kbk/lib/state.py")`` inside the function that uses it.

    state = api.pack_module("kbk/lib/state.py")
    state.char(ch).dam_mod -= 20          # KBK char_data and pc_data
    state.affect(paf).aftype = state.AFT_MALADY
    if state.skill(ch, "enhanced damage II") > 0: ...
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import api, const, flags, game_utils, instance, merc, nanny

if TYPE_CHECKING:
    import enum

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h AFT_*: what kind of thing an affect is (affect.aftype).
AFT_SPELL, AFT_SKILL, AFT_POWER, AFT_MALADY, AFT_COMMUNE, AFT_INVIS = range(6)
# KBK merc.h WEAPON_*: a weapon's value[0] as KBK numbers it (warrior_specs).
WEAPON_NAMES = ("weapon", "sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm", "staff", "hand to hand")
DED_TWOHAND, DED_SHIELD = 1, 2  # pc_data dedication
# KBK merc.h APPLY_*: the locations of KBK's affects that stock lacks.
APPLY_REGENERATION, APPLY_DAM_MOD, APPLY_ATTACK_MOD, APPLY_ENHANCED_MOD, APPLY_SIZE = 27, 28, 29, 30, 31
# KBK tables.c apply_locations: how `affects` names a location.
APPLY_NAMES = {
    0: "none", 1: "strength", 2: "dexterity", 3: "intelligence", 4: "wisdom", 5: "constitution", 6: "sex",
    7: "class", 9: "age", 10: "none", 11: "none", 12: "mana", 13: "health", 14: "moves", 15: "none", 16: "none",
    17: "armor class", 18: "hitroll", 19: "damroll", 20: "saves", 21: "save vs rod", 22: "save vs petrification",
    23: "save vs breath", 24: "save vs spell", 25: "none", 27: "regeneration", 28: "% damage received",
    30: "% damage dealt", 29: "number of attacks", 31: "size",
}


def char(ch: Living) -> Any:  # noqa: ANN401 sections.py's Player or Mob: both are Char, whose fields are KBK's char_data
    """KBK's char_data of a player or a mob (sections.py Char); of a player,
    also its pc_data (Player)."""
    return cast("Pc | Npc", ch).packs["kbk"]


def affect(paf: AFFECT_DATA) -> Any:  # noqa: ANN401 sections.py's Affect
    """KBK's part of an affect: aftype, name, owner_name, affect_list_msg,
    dispel_at_death, strippable, wait (sections.py Affect)."""
    return paf.packs["kbk"]


def original_name(ch: Living) -> str:
    """KBK ch->original_name: one's own name, whatever a disguise or a cloak
    shows (the engine's true_name)."""
    return ch.true_name


def get_name(ch: Living) -> str:
    """KBK merc.h GetName 3288: a mob's short description, a player's name."""
    return ch.short_descr if ch.is_npc() else ch.name


def set_extitle(ch: Living, title: str) -> None:
    """KBK act_info.c set_extitle 3603-3625: a space before it, unless it
    starts with a mark of punctuation."""
    if ch.is_pc:
        char(ch).extitle = title if title[:1] in (".", ",", "!", "?") else " " + title


CLOAKED_NAME = "cloaked figure"  # KBK act_move.c 3448, comm.c 2532


def cloak(ch: Living) -> None:
    """KBK act_move.c do_cloak 3419-3452 and comm.c 2499-2537: the cloak's
    affects, and the name "cloaked figure"; the true name stays."""
    from rom24 import handler_game

    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type="cloak", level=ch.level, duration=-1, location=merc.APPLY_NONE, modifier=0,
        bitvector=flags.AffectFlag.SNEAK,
    )
    affect(af).aftype = AFT_POWER
    affect(af).affect_list_msg = "grants silent movement and a shrouded disguise"
    ch.affect_add(af)
    affect(af).affect_list_msg = ""
    for location, modifier in (
        (merc.APPLY_HIT, ch.level * 5),
        (merc.APPLY_MOVE, ch.level * 2),
        (merc.APPLY_MANA, ch.level * 2),
        (merc.APPLY_DAMROLL, 5),
        (merc.APPLY_HITROLL, 5),
    ):
        af.location, af.modifier = location, modifier
        ch.affect_add(af)
    ch.true_name = ch.true_name  # the name of its file, before it changes
    ch.name = CLOAKED_NAME
    char(ch).cloaked = 1


def do_cloak(ch: Living, arg: str) -> None:
    """KBK act_move.c do_cloak 3394-3460: uncovers one who is cloaked (with
    no word when ``arg`` is "auto"), else tries to cloak."""
    if ch.is_affected("cloak"):
        ch.affect_strip("cloak")
        ch.name = ch.true_name
        if ch.is_affected("eye of the predator"):
            ch.affect_strip("eye of the predator")
        if arg.lower() != "auto":
            ch.send("You throw your cloak to the side, exposing yourself.\n")
        char(ch).cloaked = 0
        return
    if game_utils.number_percent() < ch.get_skill("cloak"):
        cloak(ch)
        improve(ch, "cloak", True, 6)
        ch.send("You cloak your presence.\n")
    else:
        improve(ch, "cloak", False, 3)
        ch.send("You fail to cloak yourself.\n")


def own_name_back(ch: Living, paf: AFFECT_DATA) -> None:
    """KBK handler.c affect_remove 1590-1596: the end of a disguise, or of
    any affect of the cloak, gives one's own name back; the cloak's also
    ends the cloaked state."""
    if paf.type == "disguise":
        ch.name = ch.true_name
    elif paf.type == "cloak":
        ch.name = ch.true_name
        char(ch).cloaked = 0


# --- who and what is where ---------------------------------------------------------------------


def characters() -> list[Living]:
    """KBK char_list: every character, the newest first."""
    return list(reversed(list(instance.characters.values())))


def playing() -> list[Living]:
    """KBK descriptor_list, those CON_PLAYING: each one's character."""
    return [
        cast("Living", d.character)  # Living: a playing descriptor holds its character
        for d in list(merc.descriptor_list)
        if d.is_connected(nanny.con_playing) and d.character is not None
    ]


def room(vnum: int) -> Room | None:
    """KBK get_room_index: the room of that vnum, if the world has it."""
    ids = instance.instances_by_room.get(vnum)
    return instance.rooms[ids[0]] if ids else None


def people(where: Room | None) -> list[Living]:
    """KBK room->people, the newest arrival first, as a list the room may
    change under (C's vch_next). One that is out of the game is left out."""
    if where is None:
        return []
    return [instance.characters[number] for number in where.people[:] if number in instance.characters]


def move(ch: Living, to: Room | None) -> None:
    """KBK char_from_room, then char_to_room; a room that is not here moves no one."""
    if to is None:
        return
    if ch.in_room is not None:
        ch.in_room.get(ch)
    to.put(ch)


def carrying(ch: Living) -> list[Items]:
    """KBK ch->carrying: all one has, worn or not, the newest first
    (obj_to_char puts it at the head), as a list that may change under."""
    return [instance.items[number] for number in ch.inventory[:] if number in instance.items]


def holder(obj: Items) -> Living | None:
    """KBK obj->carried_by: the one who holds it itself, not in a bag."""
    env = obj.environment
    return cast("Living", env) if env is not None and env.is_living else None


def recall_room(ch: Living) -> Room | None:
    """KBK hometown_table[ch->hometown].recall: where ``ch`` recalls to."""
    towns = api.pack_module("kbk/lib/creation_helpers.py").HOMETOWNS
    town = cast("int", char(ch).hometown)
    return room(towns[town].recall) if 0 <= town < len(towns) else None


def guild_room(where: Room) -> bool:
    """KBK room->guild != 0: a class's guild room. The area converter keeps
    no room's guild, so a room counts when a class lists it among its
    guild_rooms (KBK's class_table rooms)."""
    return any(where.vnum in guild.guild_rooms for guild in const.guild_table.values())


def is_explore(where: Room | None) -> bool:
    """KBK merc.h IS_EXPLORE 3245: the room's area counts for exploration."""
    area = where.in_area if where is not None else None
    return bool(area is not None and area.packs["kbk"].explore)


def played(ch: Living) -> int:
    """KBK ch->played + current_time - ch->logon: the seconds a player has
    played, this session too."""
    pc = cast("Pc", ch)  # Pc: only a player has played and logon
    return pc.played + int(merc.current_time - pc.logon)


def do(ch: Living, command: str, argument: str = "") -> None:
    """KBK ``do_<command>(ch, argument)``: the command's function, if the game has it."""
    run = getattr(ch, "do_" + command, None)
    if run is not None:
        run(argument)


def wait_state(ch: Living, npulse: int) -> None:
    """KBK tracerah.c WAIT_STATE 618-627: ``ch`` waits at least so many
    pulses; one of the highest trust waits for nothing (the engine's
    state_checks.WAIT_STATE, stock's macro, has no such test)."""
    if ch.trust == merc.MAX_LEVEL:
        npulse = 0
    ch.wait = max(ch.wait, int(npulse))


def add_wait_state(ch: Living, npulse: int) -> None:
    """KBK tracerah.c ADD_WAIT_STATE 609-616: so many pulses more."""
    wait_state(ch, ch.wait + npulse)


def by_id(number: int | None) -> Living | None:
    """The character of that instance id (ch.master, ch.leader, ...), if it
    is still in the game."""
    return instance.characters.get(number) if number else None


def by_name(name: str, case: bool = True) -> Living | None:
    """KBK lookup.c find_char_by_name 51-74: the player (never a mob) whose
    own name is ``name``, in the same case (strcmp). ``case`` False: KBK's
    str_cmp, which reads no case (tracerah.c blizzard_update 2027)."""
    for ch in instance.characters.values():
        own = original_name(ch) if ch.is_pc else ""
        if own and (own == name if case else own.lower() == name.lower()):
            return ch
    return None


def owner(paf: AFFECT_DATA | None) -> Living | None:
    """KBK find_char_by_name(paf->owner_name), of a character's affect or a
    room's: the player who gave it; None for no affect or no owner."""
    return by_name(cast("str", affect(paf).owner_name)) if paf is not None else None


def skill(ch: Living, name: str) -> int:
    """KBK get_skill: 0 for a skill that is not here yet (the engine's
    get_skill would log each such name as a bug)."""
    return ch.get_skill(name) if name in const.skill_table else 0


def learned(ch: Living, name: str) -> int:
    """KBK ch->pcdata->learned[sn]: what a player has learned, its level
    aside. A mob has no pcdata (KBK's C would read NULL): it gets its skill."""
    return cast("Pc", ch).learned.get(name, 0) if ch.is_pc else skill(ch, name)


def learn(ch: Living, name: str, value: int) -> None:
    """KBK ch->pcdata->learned[sn] = value. A mob has no pcdata (KBK would
    crash); a name KBK has no skill of writes nowhere."""
    if ch.is_pc and name in const.skill_table:
        cast("Pc", ch).learned[name] = value


def _guild(ch: Living) -> const.Guild:
    """KBK class_table[ch->class]: a mob's class is 0, the first (the
    warrior), and so is a player's before it chose one."""
    return ch.guild if ch.is_pc and ch.guild is not None else const.first_guild()


def class_name(ch: Living) -> str:
    """KBK class_table[ch->class].name."""
    return _guild(ch).name


def class_kind(ch: Living) -> str:
    """KBK class_table[ch->class].ctype: "caster", "communer", "sing" or
    "fighter"."""
    return cast("str", getattr(_guild(ch), "ctype", "fighter"))


def skill_level(ch: Living, name: str) -> int:
    """KBK skill_table[sn].skill_level[ch->class]."""
    return _guild(ch).level_of(const.skill_table[name])


def spell_aftype(ch: Living) -> int:
    """KBK extra.c get_spell_aftype 1240-1251: a communer's affect is a
    supplication's (AFT_COMMUNE), anyone else's a spell's."""
    return AFT_COMMUNE if class_kind(ch) == "communer" else AFT_SPELL


def improve(ch: Living, name: str, success: bool, multiplier: int) -> None:
    """KBK check_improve: a player may learn from it; a mob never does."""
    if ch.is_pc and name in const.skill_table:
        cast("Pc", ch).check_improve(name, success, multiplier)


def flag[F: enum.IntFlag](family: type[F], name: str) -> F:
    """A flag of KBK's by its name; nothing (0) while no file adds it."""
    return flags.lookup(family, name) or family(0)


def weapon_stat(weapon: Items, name: str) -> bool:
    """KBK IS_WEAPON_STAT, by the flag's name: "sharp", "shadowbane"."""
    return bool(weapon.weapon_flags & flag(flags.WeaponFlag, name))


def hitroll(ch: Living) -> int:
    """KBK merc.h GET_HITROLL: one's hitroll alone (stock adds strength)."""
    return ch.hitroll


def damroll(ch: Living) -> int:
    """KBK merc.h GET_DAMROLL: one's damroll alone (stock adds strength)."""
    return ch.damroll


DUAL_WIELD = "dual_wield"  # the place of KBK's second weapon


def second_weapon(ch: Living) -> Items | None:
    """What ``ch`` wields in its second hand: KBK's WEAR_DUAL_WIELD, the
    pack's place "dual_wield" (flags/progs2_wear_slots.py)."""
    return ch.get_eq(DUAL_WIELD)


def count_hands(ch: Living) -> int:
    """KBK tracerah.c count_hands: the hands that hold something. A two-handed
    weapon (for one smaller than large), a staff, a polearm or a spear takes
    both."""
    count = 0
    if ch.get_eq("light"):
        count += 1
    weapon = ch.get_eq("main_hand")
    if weapon:
        count += 1
        kind = weapon.value[0]
        if (ch.size < merc.SIZE_LARGE and weapon.weapon_flags & flags.WeaponFlag.TWO_HANDED) or kind in (
            "staff", "polearm", "spear",
        ):
            count += 1
    count += bool(ch.get_eq("held")) + bool(ch.get_eq("off_hand")) + bool(second_weapon(ch))
    return count


def percent(now: int, most: int) -> int:
    """KBK merc.h PERCENT: 0 of nothing."""
    return 0 if most == 0 else game_utils.c_div(now * 100, most)


def urange(low: int, value: int, high: int) -> int:
    """KBK merc.h URANGE."""
    return low if value < low else high if value > high else value


def beats(name: str) -> int:
    """KBK skill_table[sn].beats."""
    return const.skill_table[name].beats


def msg_off(name: str) -> str:
    """KBK skill_table[sn].msg_off; "" for a name the game has not."""
    row = const.skill_table.get(name)
    return row.msg_off if row is not None else ""


def is_good(ch: Living) -> bool:
    """KBK merc.h IS_GOOD: any alignment above 0 (stock: 350 and up)."""
    return ch.alignment >= 1


def is_evil(ch: Living) -> bool:
    """KBK merc.h IS_EVIL: any alignment below 0 (stock: -350 and down)."""
    return ch.alignment <= -1


def is_neutral(ch: Living) -> bool:
    """KBK merc.h IS_NEUTRAL: neither good nor evil (alignment 0)."""
    return not is_good(ch) and not is_evil(ch)


def is_newbie(ch: Living) -> bool:
    """KBK act_info.c isNewbie 4442-4451."""
    return ch.is_pc and bool(char(ch).newbie)


def ghost_timer(ch: Living) -> int:
    """KBK ch->ghost: the ticks left as a short ghost after a death
    (Player.ghost_timer); a mob has none."""
    return cast("int", char(ch).ghost_timer) if ch.is_pc else 0


def is_permanent_ghost(ch: Living) -> bool:
    """This pack's permanent ghost (hooks/ghosts.py, Player.ghost)."""
    return ch.is_pc and bool(char(ch).ghost)


def is_ghost(ch: Living) -> bool:
    """KBK ch->ghost > 0, where the pack's permanent ghost counts too."""
    return is_permanent_ghost(ch) or ghost_timer(ch) > 0


def mob_vnum(ch: Living) -> int:
    """A mob's index vnum (ch->pIndexData->vnum); a player's 0."""
    return cast("int", getattr(ch, "vnum", 0)) if ch.is_npc() else 0


def cabal_guard(ch: Living) -> bool:
    """KBK merc.h IS_CABAL_GUARD: a mob with the inner_guardian flag."""
    return bool(ch.is_npc() and ch.act & flag(flags.ActFlag, "inner_guardian"))


def cabal_outer_guard(ch: Living) -> bool:
    """KBK merc.h IS_CABAL_OUTER_GUARD: a mob with the outer_guardian flag."""
    return bool(ch.is_npc() and ch.act & flag(flags.ActFlag, "outer_guardian"))
