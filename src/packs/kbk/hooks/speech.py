"""KBK's talk (act_comm.c): its answers to the engine's hooks of talk, and
its channels. say, reply, yell, emote, pmote and gtell are stock's commands;
what stops one's mouth, what garbles it and who is deaf is here. KBK's own
commands (tell, whisper, globaltalk, cb) ask the same hooks
(commands/cmds_info_comm.py). KBK's colour codes are left out."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, merc
from rom24.flags import CommFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    import types

    from rom24.living import Living

# The commands that KBK stops before they look at their words or at another
# (act_comm.c 1197-1219, 1301-1319, 1418-1430, 2397-2409).
_STOPPED_FIRST = {
    "reply": "reply",
    "yell": "yell",
    "emote": "emote",
    ",": "emote",
    "pmote": "pmote",
    "gtell": "gtell",
    ";": "gtell",
}
# What one hears to be in capitals, from one who is deafened (upstring).
_SHOUTED = ("tell", "reply", "yell", "gtell", "cb")


def _extra() -> types.ModuleType:
    return api.pack_module("kbk/lib/extra_helpers.py")


# The file's name comes before sys_handler.py's, so its refusals (timestop, a
# snare) are asked first: KBK's interpret makes them before the command runs.
@api.hook(api.hooks.command_refusal)
def command_refusal(ch: Living, command: str, position: int, argument: str) -> str | None:
    """Stop reply, yell, emote, pmote and gtell before they read their words, when the mouth is stopped.
    Returns the reason text, or None. Reply and emote under NOTELL or NOEMOTE are left to the command itself."""
    channel = _STOPPED_FIRST.get(command)
    if channel is None or ch.position < position:
        return None
    # What KBK's command asks before: do_reply 1202, do_emote and do_pmote 1418, 1462.
    if channel == "reply" and ch.comm & CommFlag.NOTELL:
        return None
    if channel in ("emote", "pmote") and not ch.is_npc() and ch.comm & CommFlag.NOEMOTE:
        return None
    return cast("str", _extra().mouth_stopped(ch, channel)) or None


@api.hook(api.hooks.speech)
def speech(ch: Living, text: str, channel: str) -> str:
    """KBK act_comm.c garble 799-822 and upstring 845-857. One who is deafened
    yells what it would say or whisper (do_say 887-891)."""
    if channel == "kept tell":
        return text  # KBK keeps it as typed (1146, 1229, 1268)
    extra = _extra()
    reason = extra.mouth_stopped(ch, channel)
    if reason:
        ch.send(reason + "\n")
        return ""
    text = cast("str", extra.garble(ch, text))
    if ch.is_affected("deafen"):
        if channel in ("say", "whisper"):
            ch.do_yell(text)
            return ""
        if channel in _SHOUTED:
            return cast("str", extra.upstring(text))
    return text


@api.hook(api.hooks.hears)
def hears(ch: Living, listener: Living, channel: str) -> bool:
    """KBK act_comm.c do_tell 1141-1158, do_reply 1237-1241, do_yell 1343."""
    if channel in ("tell", "yell") and listener.is_affected("shock sphere"):
        return False
    return not (channel in ("tell", "reply") and not ch.is_immortal() and listener.is_affected("deafen"))


@api.hook(api.hooks.talk_line)
def talk_line(ch: Living, listener: Living, line: str, channel: str) -> str | None:
    """Who cannot quite hear (KBK act_comm.c do_say 897-910, do_whisper), and
    who is told the own name of one behind a cloak or a disguise: an
    immortal, and an Ancient who hears it say something. KBK's act_new has $f
    and $F for it (comm.c 3142-3147)."""
    if channel in ("say", "whisper") and (
        listener.is_affected("shock sphere") or (not ch.is_immortal() and listener.is_affected("deafen"))
    ):
        return "$n says something you can't quite hear."
    if channel in ("tell", "reply"):
        if ch.is_immortal():
            line = line.replace("$N", terminal.as_typed(listener.true_name))
        return line.replace("$n", terminal.as_typed(ch.true_name)) if listener.is_immortal() else line
    knows = listener.is_immortal() or (
        channel == "say" and api.pack_module("kbk/lib/cabals_helpers.py").of(listener) == "ancient"
    )
    if not knows:
        return None
    shown, own = terminal.as_typed(ch.name), terminal.as_typed(ch.true_name)
    if channel in ("say", "whisper", "yell") and ch.is_affected("cloak"):
        return line.replace("$n", "A %s [[%s]]" % (shown, own))
    if channel == "globaltalk" and shown.lower() != own.lower():
        return line.replace("$n", "%s (%s)" % (shown, own))
    return None


@api.hook(api.hooks.spoke)
def spoke(ch: Living, text: str, channel: str) -> None:
    """KBK act_comm.c do_say 932-933: the cabal items and the bloodoath hear
    what is said. do_gtell 2436: one reads what one told the group."""
    if channel == "say":
        api.pack_module("kbk/lib/cabals_helpers.py").report_cabal_items(ch, text)
        api.pack_module("kbk/commands/cabals_morecabal_empire.py").check_bloodoath(ch, text)
    elif channel == "gtell":
        handler_game.act("You tell the group '$t'", ch, text, None, merc.TO_CHAR, merc.POS_SLEEPING)
