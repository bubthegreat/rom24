"""KBK's words: what stops one's mouth, the yell that the game makes one give (act_comm.c do_myell),
garble, and the small text functions of KBK's C (str_prefix, upstring,
timestamp). Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/extra_helpers.py")`` inside the function that uses
it.

    extra = api.pack_module("kbk/lib/extra_helpers.py")
    extra.myell(victim, "Help! %s is hurting me!" % state_checks.PERS(ch, victim))
    if extra.prefix(arg, "equipment"): ...
"""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc
from rom24.flags import CommFlag

if TYPE_CHECKING:

    from rom24.handler_room import Room
    from rom24.living import Living


# What stops one's mouth, and what one is told then (KBK act_comm.c), in the
# order of each command. ``channel`` is as in the engine's hooks of talk.
SILENCE = ("silence", "You cannot find the words within you.")
TIGERCLAW = ("tigerclaw", "Your throat constricts too painfully.")
GAG = ("gag", "You find difficultly talking.")
STOPS = {
    "reply": (TIGERCLAW, GAG),
    "yell": (TIGERCLAW, SILENCE, GAG),
    "emote": (GAG,),
    "pmote": (GAG,),
    "gtell": (SILENCE, GAG),
    "auction": (SILENCE, GAG),
    "question": (TIGERCLAW, GAG),
    "answer": (TIGERCLAW, GAG),
    "order": (TIGERCLAW, GAG),
    "globaltalk": (SILENCE, TIGERCLAW, ("gag", "That won't work with a gag in your mouth.")),
}


def mouth_stopped(ch: Living, channel: str) -> str:
    """Why ``ch`` may not talk that way; "": it may. Say, whisper, tell, cb
    and what KBK has not (shout, gossip) have all three."""
    for name, told in STOPS.get(channel, (SILENCE, TIGERCLAW, GAG)):
        if ch.is_affected(name):
            return told
    return ""


def prefix(word: str, whole: str) -> bool:
    """KBK ``!str_prefix(word, whole)``: ``word`` starts ``whole``, case
    aside. An empty word starts every text."""
    return whole.lower().startswith(word.lower())


def timestamp() -> str:
    """KBK act_wiz.c timestamp 8118-8123: strftime "%l:%M%P" of the game's time."""
    moment = time.localtime(merc.current_time)
    return "%2d:%02d%s" % ((moment.tm_hour % 12) or 12, moment.tm_min, "am" if moment.tm_hour < 12 else "pm")


def upstring(text: str) -> str:
    """KBK act_comm.c upstring 845-857: C's UPPER on each letter."""
    return "".join(letter.upper() if "a" <= letter <= "z" else letter for letter in text)


def garble(ch: Living, text: str) -> str:
    """KBK act_comm.c garble 799-822: one under garble says random letters,
    one draw for each letter."""
    if not ch.is_affected("garble"):
        return text
    out = []
    for letter in text:
        if "A" <= letter <= "Z":
            out.append(chr(game_utils.number_range(65, 90)))
        elif "a" <= letter <= "z":
            out.append(chr(game_utils.number_range(97, 122)))
        else:
            out.append(letter)
    return "".join(out)


def myell(ch: Living, text: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: a yell for help that the game makes
    (not typed), heard in the area. An enforcer hears it as a yell in panic,
    ungarbled."""
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not text:
        ch.send("Yell what?\n")
        return
    if ch.is_affected("tigerclaw"):
        ch.send("Your throat constricts too painfully.\n")
        return
    if ch.is_affected("gag"):
        ch.send("You find difficultly talking.\n")
        return
    text = garble(ch, text)
    if ch.is_affected("deafen"):
        text = upstring(text)
    handler_game.act("You yell '$t'", ch, text, None, merc.TO_CHAR)
    area = cast("Room", ch.in_room).area  # Room: one who yells stands somewhere
    state = api.pack_module("kbk/lib/state.py")
    for other in cast("list[Living]", state.playing()):
        if (
            other is not ch
            and other.in_room is not None
            and other.in_room.area == area
            and not other.comm & CommFlag.QUIET
        ):
            if state.char(other).cabal != "enforcer":
                text = garble(ch, text)
                handler_game.act("$n yells '$t'", ch, text, other, merc.TO_VICT)
            else:
                handler_game.act("$n yells in panic '$t'", ch, text, other, merc.TO_VICT)
