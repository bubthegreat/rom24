"""How KBK shows a thing, a person and a room (act_info.c): its answers to
the engine's hooks of what one sees. `look`, `read`, `inventory` and
`equipment` are stock's commands; with these they show what KBK's do. KBK's
colour codes are left out, as the area converter leaves them out."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_ch, instance, merc, state_checks
from rom24.flags import AffectFlag, CommFlag, ExtraFlag, PlrFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    import types
    from collections.abc import Iterable

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK's own flags, as flags/flags.py has them (the same name and bit is no change).
HIDDEN = api.flag(api.ExtraFlag, "hidden", 1 << 28)
CAMOUFLAGE = api.flag(api.AffectFlag, "camouflage", 1 << 30)

# KBK act_info.c 36-58 where_name: its words where they are not stock's.
api.wear_label("about_body", "<worn on body>      ")
api.wear_label("waist", "<worn on waist>     ")

# KBK tables.c 1109-1123 sector_table names, by sector.
SECTORS = "inside city field forest hills mountains water water unused air desert road underwater".split()


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


@api.hook(api.hooks.name_seen)
def name_seen(ch: Living, viewer: Living) -> str:
    """KBK act_info.c pers 5001-5021 (merc.h PERS)."""
    if not viewer.can_see(ch):
        return "An Immortal" if ch.is_immortal() and not ch.is_npc() else "someone"
    if ch.is_npc():
        return ch.short_descr
    return "a cloaked figure" if ch.is_affected("cloak") else ch.name


# --- things --------------------------------------------------------------------------


def thing(item: Items, viewer: Living, short: bool) -> str:
    """KBK act_info.c format_obj_to_char 119-163."""
    if (short and not item.short_descr) or not item.description:
        return ""
    buf = ""
    if state_checks.affect_find(item.affected, "unholy bless") is not None:
        buf += "(Unholy Blessing) "
    if item.extra_flags & ExtraFlag.INVIS:
        buf += "(Invis) "
    if viewer.is_affected(AffectFlag.DETECT_EVIL) and item.extra_flags & ExtraFlag.EVIL:
        buf += "(Red Aura) "
    if viewer.is_affected(AffectFlag.DETECT_GOOD) and item.extra_flags & ExtraFlag.BLESS:
        buf += "(Blue Aura) "
    if viewer.is_affected(AffectFlag.DETECT_MAGIC) and item.extra_flags & ExtraFlag.MAGIC:
        buf += "(Magical) "
    if item.extra_flags & ExtraFlag.GLOW:
        buf += "(Glowing) "
    if item.extra_flags & ExtraFlag.HUM:
        buf += "(Humming) "
    if item.extra_flags & HIDDEN and viewer.is_immortal():
        buf += "(Hidden) "
    return buf + terminal.as_typed(item.short_descr if short else item.description)


@api.hook(api.hooks.item_line)
def item_line(item: Items, viewer: Living, short: bool) -> str:
    """KBK act_info.c show_list_to_char 170-300 and showEq 4353-4384: a hidden
    thing on the ground is shown to immortals only. A list adds the vnum for
    a mob and for holy light; the places, for an immortal with holy light."""
    if not short and item.extra_flags & HIDDEN and not viewer.is_immortal():
        return ""
    text = thing(item, viewer, short)
    light = viewer.act & PlrFlag.HOLYLIGHT
    if (light or viewer.is_npc()) and (not item.equipped_to or (light and viewer.is_immortal())):
        text += "  [[%5d]]" % item.vnum
    return text


# --- people --------------------------------------------------------------------------


@api.hook(api.hooks.char_marks)
def char_marks(victim: Living, viewer: Living) -> str:
    """KBK act_info.c show_char_to_char_0 311-388. KBK's "(Ghost)" (char_data
    ghost) is the engine's ``marks``: this pack's ghosts (hooks/ghosts.py).
    KBK's "(GHOST)" for one who has just died (pc_data death_status) is not
    here: the pack has no such state."""
    state = _state()
    buf = ""
    if viewer.is_immortal() and victim.is_npc():
        buf += "[[Mob: %d]] " % cast("Npc", victim).vnum
    shroud = victim.is_affected("shroud")
    for shown, mark in (
        (state.is_newbie(victim), "(NEWBIE) "),
        (victim.is_affected(AffectFlag.INVISIBLE), "(Invis) "),
        (victim.invis_level > merc.LEVEL_HERO, "(Wizi) "),
        (victim.is_affected("earthfade"), "(Earthfade) "),
        (victim.is_affected(AffectFlag.HIDE), "(Hide) "),
        (victim.get_skill("veil of the opaque") == 100, "(Veiled) "),
        (victim.is_affected("aura"), "(Aura) "),
        (victim.is_affected(CAMOUFLAGE), "(Camouflage) "),
        (victim.is_affected(AffectFlag.CHARM), "(Charmed) "),
        (victim.is_affected(AffectFlag.PASS_DOOR), "(Translucent) "),
        (victim.is_affected(AffectFlag.FAERIE_FIRE), "(Pink Aura) "),
        (victim.is_affected("incandescense"), "(Glowing) "),
        (victim.is_affected("faerie fog"), "(Purple Aura) "),
        (True, terminal.as_typed(api.hooks.marks(victim))),
        (victim.is_evil() and viewer.is_affected(AffectFlag.DETECT_EVIL), "(Red Aura) "),
        (victim.is_good() and viewer.is_affected(AffectFlag.DETECT_GOOD), "(Golden Aura) "),
        (victim.is_affected(AffectFlag.SANCTUARY) and not shroud, "(White Aura) "),
        (shroud, "(Black Aura) "),
        (victim.is_affected("snare"), "(Ensnared) "),
    ):
        if shown:
            buf += mark
    if (
        not victim.is_npc()
        and victim.is_affected("cloak")
        and (viewer.level > merc.LEVEL_HERO or api.pack_module("kbk/lib/cabals_helpers.py").of(viewer) == "ancient")
    ):
        buf += "[[%s]] " % victim.true_name
    return buf


@api.hook(api.hooks.char_line)
def char_line(victim: Living, viewer: Living) -> str:
    """KBK act_info.c show_char_to_char_0 302-541: a mob by its long
    description in any position; no title for one who is cloaked or
    disguised, whom an immortal sees through."""
    buf = api.hooks.char_marks(victim, viewer)
    if victim.is_npc():
        return buf + terminal.as_typed(victim.long_descr)
    disguised = victim.is_affected("disguise")
    # KBK capitalize: the first letter up, the rest down.
    buf += terminal.as_typed(game_utils.capitalize(state_checks.PERS(victim, viewer)))
    if (
        not viewer.comm & CommFlag.BRIEF
        and victim.position == merc.POS_STANDING
        and not viewer.on
        and not victim.is_affected("cloak")
        and not disguised
    ):
        buf += terminal.as_typed(cast("Pc", victim).title)
    if viewer.is_immortal() and disguised:
        buf += " (%s in disguise)" % victim.true_name
    buf += handler_ch.position_words(victim, viewer)
    return buf[:1].upper() + buf[1:] + "\n"


@api.hook(api.hooks.show_people)
def show_people(viewer: Living, people: Iterable[int]) -> bool | None:
    """KBK act_info.c show_char_to_char 678-729: in a globe of darkness one
    sees only the eyes of those who see in the dark (KBK reads the infrared
    of the one seen)."""
    if not dark_by_globe(viewer):
        return None
    for rch in [instance.characters[number] for number in people]:
        if rch is not viewer and viewer.trust >= rch.invis_level and rch.is_affected(AffectFlag.INFRARED):
            viewer.send("You see glowing red eyes watching YOU!\n")
    return True


@api.hook(api.hooks.description_seen)
def description_seen(victim: Living, viewer: Living) -> str | None:
    """KBK act_info.c showDesc 4303-4317."""
    return "The figure is buried deep within a dark colored cloak.\n" if victim.is_affected("cloak") else None


@api.hook(api.hooks.gear_seen)
def gear_seen(victim: Living, viewer: Living) -> bool:
    """KBK act_info.c showEq 4359 and showInventory 4388."""
    return not victim.is_affected("cloak")


_HEALTH = (  # KBK act_info.c 4319-4350 showHealth
    (100, " is in excellent condition."),
    (90, " has a few scratches."),
    (75, " has some small wounds and bruises."),
    (50, " has quite a few wounds."),
    (30, " is bleeding profusely."),
    (15, " is writhing in agony."),
    (0, " is convulsing on the ground."),
)


@api.hook(api.hooks.condition_words)
def condition_words(victim: Living, percent: int) -> str:
    """Answer condition_words: the words for a health percent, from the table. Under 0 is bleeding to death."""
    return next((words for least, words in _HEALTH if percent >= least), " is bleeding to death.")


# --- the room ------------------------------------------------------------------------


def dark_by_globe(ch: Living) -> bool:
    """KBK act_info.c 685-702 and 1488-1508: a globe of darkness hides the
    room from a player who is no dark-elf, unless what one wears gives a
    light of 8 (a glowing thing 1, a light 3)."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    if ch.is_npc() or ch.race.name == "dark-elf" or not raffects.room_affected(ch.in_room, "globe of darkness"):
        return False
    worn = [instance.items[i] for i in ch.equipped.values() if i is not None and i in instance.items]
    second = _state().second_weapon(ch)
    if second is not None and second not in worn:
        worn.append(second)  # KBK's WEAR_DUAL_WIELD is one of its MAX_WEAR
    light = 0
    for obj in worn:
        if obj.extra_flags & ExtraFlag.GLOW:
            light += 1
        if obj.item_type == merc.ITEM_LIGHT:
            light += 3
    return light < 8


@api.hook(api.hooks.too_dark)
def too_dark(ch: Living, room: Room) -> bool:
    """KBK act_info.c do_look 1481-1508: one with infrared sees in the dark;
    a globe of darkness hides the room from all but immortals."""
    if ch.is_npc():
        return False
    if not ch.act & PlrFlag.HOLYLIGHT and room.is_dark() and not ch.is_affected(AffectFlag.INFRARED):
        return True
    return not ch.is_immortal() and dark_by_globe(ch)


def _is_builder(ch: Living, room: Room) -> bool:
    """KBK olc.h 257 IS_BUILDER, by the area's builders only (OLC's
    security is not here)."""
    area = instance.area_templates.get(room.area)  # its name is the key
    if ch.is_npc() or area is None:
        return False
    builders = cast("str", area.packs["kbk"].builders)
    return ch.name in builders or "All" in builders


@api.hook(api.hooks.room_mark)
def room_mark(room: Room, viewer: Living) -> str:
    """KBK act_info.c do_look 1524-1534."""
    if not viewer.is_immortal() or not (viewer.is_npc() or viewer.act & PlrFlag.HOLYLIGHT or _is_builder(viewer, room)):
        return ""
    sector = SECTORS[room.sector_type] if 0 <= room.sector_type < len(SECTORS) else "undefined"
    return " [[Room: %d]] [[Area: %s]] [[Sector: %s]]" % (room.vnum, room.area, sector)


@api.hook(api.hooks.room_lines)
def room_lines(room: Room, viewer: Living) -> str:
    """KBK act_info.c 1541-1554: what `look` shows of the room's affects:
    their list to an immortal who has holylight or builds the area (KBK's
    do_raffects, commands/wiz_world.py), the ice, the hurricane, and
    the blizzard. KBK asks for gsn_blizzard, which is "blizzard room
    affect" (const.c 7777), not the spell's own: that line never shows."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    text = ""
    if viewer.is_immortal() and (viewer.act & PlrFlag.HOLYLIGHT or _is_builder(viewer, room)):
        text += "\n" + cast("str", api.pack_module("kbk/commands/wiz_world.py").raffects(room))
    if raffects.room_affected(room, raffects.AFF_ROOM_ICE_SLICK):
        text += "\nThe ground here is covered in a sheet of ice.\n"
    if raffects.room_affected(room, "hurricane"):
        text += "\nThe billowing winds of a hurricane rage in this room.\n"
    if raffects.room_affected(room, "blizzard room affect"):
        text += "Biting winds blow furiously from a mighty blizzard here!\n"
    return text
