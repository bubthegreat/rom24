"""KBK's internal rules (handler.c, magic.c, skills.c) where the engine
asks: saving throws and dispels for every spell, skill and special
(handler_magic.saves_spell, saves_dispel, check_dispel), a skill's value
(Living.get_skill) and its learning (Pc.check_improve), a joined affect's
duration, who sleeps, private rooms, the rooms one may enter and the rooms
without magic. The code is lib/sys_handler.py."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, hooks, merc

if TYPE_CHECKING:
    import types

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living


def _lib() -> types.ModuleType:
    return api.pack_module("kbk/lib/sys_handler.py")


@api.hook(api.hooks.saving_throw)
def saving_throw(level: int, victim: Living, dam_type: int) -> bool:
    """KBK magic.c saves_spell 253-301."""
    return cast("bool", _lib().saves_spell(level, victim, dam_type))


@api.hook(api.hooks.dispel_save)
def dispel_save(dis_level: int, spell_level: int, duration: int) -> bool:
    """KBK magic.c saves_dispel 304-314."""
    return cast("bool", _lib().saves_dispel(dis_level, spell_level, duration))


@api.hook(api.hooks.dispel)
def dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """KBK magic.c check_dispel 10479-10503."""
    return cast("bool", _lib().check_dispel(dis_level, victim, sn))


@api.hook(api.hooks.skill_of)
def skill_of(ch: Living, sn: str | int) -> int:
    """KBK handler.c get_skill 412-553."""
    return cast("int", _lib().get_skill(ch, sn))


@api.hook(api.hooks.improve_skill)
def improve_skill(ch: Pc, sn: str, success: bool, multiplier: int) -> bool:
    """KBK skills.c check_improve 577-635."""
    _lib().check_improve(ch, sn, success, multiplier)
    return True


@api.hook(api.hooks.wait_pulses)
def wait_pulses(ch: Living, pulses: int, what: str) -> int:
    """KBK tracerah.c WAIT_STATE 618-627: one of the highest trust waits for
    nothing. A potion makes one wait a round (act_obj.c do_quaff 2207)."""
    if ch.trust == merc.MAX_LEVEL:
        return 0
    return merc.PULSE_VIOLENCE if what == "quaff" else pulses


@api.hook(api.hooks.joined_duration)
def joined_duration(old: AFFECT_DATA, new: AFFECT_DATA, holder: Living | Room) -> int:
    """KBK handler.c affect_join 1746-1768; a room's join is affect_join_room
    4169-4189, which adds the two, as stock does."""
    if getattr(holder, "is_room", False):
        return new.duration + old.duration
    return cast("int", _lib().joined_duration(old, new))


@api.hook(api.hooks.affect_refused)
def affect_refused(ch: Living, paf: AFFECT_DATA) -> bool:
    """KBK handler.c affect_to_char 1517-1531: sleep."""
    return cast("bool", _lib().sleep_refused(ch, paf))


@api.hook(api.hooks.room_private)
def room_private(room: Room) -> bool:
    """KBK handler.c room_is_private 3049-3073 returns FALSE before it
    looks: no room is private."""
    return False


@api.hook(api.hooks.refusal)
def refusal(ch: Living, deed: hooks.Deed, target: Living | Items | Room | None) -> str | None:
    """KBK magic.c obj_cast_spell 931-936: a spell of an object or a prog
    fizzles in a room without magic. KBK handler.c can_see_room 3076-3100:
    the rooms of the low levels, of the newbies and of no newbies."""
    if deed == "invoke" and target is not None:
        if cast("Room", target).room_flags & _state().flag(api.RoomFlag, "no_magic"):
            handler_game.act("$n's spell fizzles.", ch, None, None, merc.TO_ROOM)
            return "Your spell fizzles and dies."
        return None
    if deed != "enter":
        return None
    return _barred(ch, cast("Room", target))


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _barred(ch: Living, room: Room) -> str | None:
    """KBK can_see_room's own rules; stock's (the level of 5 for a newbies'
    room) the engine has asked first. Left out: KBK let only one under newbie
    protection into a newbies' room. A cabal ends that at the first tick, and
    shut a level 1 character in the mud school."""
    state = _state()
    flags = room.room_flags
    newbie = bool(ch.is_pc and state.char(ch).newbie)
    here = ch.in_room
    low = state.flag(api.RoomFlag, "low_only")
    if flags & low and ch.level > 10 and not (here is not None and here.room_flags & low):
        return "That place is for the low levels."
    if flags & state.flag(api.RoomFlag, "no_newbie") and newbie:
        return "That place is not for newbies."
    return None


@api.hook(api.hooks.character_affect_ended)
def own_name_back(ch: Living, paf: AFFECT_DATA) -> None:
    """KBK handler.c affect_remove 1590-1596: a disguise or a cloak ends,
    and one's own name is back."""
    api.pack_module("kbk/lib/state.py").own_name_back(ch, paf)


# KBK interp.c 679: what one stunned by the power word may still do.
_STUNNED_MAY = ("score", "look", "who", "affects", "group", "gt", "gtell", ":", "astrip", "immtalk")


@api.hook(api.hooks.command_refusal)
def command_refusal(ch: Living, command: str, position: int, argument: str) -> str | None:
    """KBK interp.c interpret 668-710: timestop leaves only immtalk; the
    power word's stun a few looks and talk; hold person, resurrect and a
    snare only immtalk and astrip; forget refuses a command of a fight, but
    flee, three times in four. A word that is no command (a social) is
    refused by all but forget. KBK's next test, of a dead spirit
    (death_status HAS_DIED), never holds: KBK sets it nowhere."""
    from rom24 import game_utils

    if ch.is_affected("timestop") and command not in ("immtalk", ":"):
        return "Time has frozen for you and you are trapped between ticks of the clock..."
    if ch.is_affected("power word stun") and command not in _STUNNED_MAY:
        return "You are far too stunned by the power word to move."
    for name, words in (
        ("hold person", "You are totally frozen."),
        ("resurrect", "You cannot concentrate while resurrecting."),
        ("snare", "Your futile struggling only manages to entangle you further!"),
    ):
        if ch.is_affected(name) and command not in ("immtalk", "astrip"):
            return words
    if (
        ch.is_affected("forget")
        and game_utils.number_percent() < 75
        and position == merc.POS_FIGHTING
        and command != "flee"
    ):
        return "You can't remember how to do that!"
    return None
