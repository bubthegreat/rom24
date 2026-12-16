"""KBK's cabals: its tables (tables.c cabal_table, cabal_restr_table,
cabal_messages) and the one lookup of a cabal that the pack's code reads.
Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/cabals_helpers.py")`` inside the function that
uses it.

A cabal is kept by its name, lowercase ("" is KBK's 0, no cabal): on a
character (``state.char(ch).cabal``), a room and a mob (their sections) and
an object (KBK keeps a number there: ``OBJECTS`` of the area converter).

Left out: KBK's arena (``cabal_down_new`` answers FALSE while one runs): the
engine has no arena.
"""

from __future__ import annotations

import json
import os
import time
from typing import TYPE_CHECKING, NamedTuple, cast

from rom24 import api, const, instance, merc, settings

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

CABAL_LEADER = 5  # KBK merc.h 768: pc_data induct of a cabal's leader
LEVEL_HERO = 51  # KBK merc.h 199: MAX_LEVEL 60 - 9
# KBK merc.h 758-765: the ranks of the Empire.
EMPIRE_ANATH, EMPIRE_NONE, EMPIRE_PBLOOD, EMPIRE_BLOOD = -1, 0, 1, 2
EMPIRE_CITIZEN, EMPIRE_SLEADER, EMPIRE_EMPEROR, EMPIRE_IMM = 3, 4, 5, 6
# KBK tables.c 894-906 empire_table: each rank's name and who entry, from anathema (-1).
EMPIRE_TABLE = (
    ("anathema", "[ANATHEMA] "),
    ("nonempire", ""),
    ("prebloodoath", ""),
    ("bloodoath", "[BLOODOATH] "),
    ("citizen", "[CITIZEN] "),
    ("leader", "[LEADER] "),
    ("emperor", "[EMPEROR] "),
    ("immortal", ""),
)
GHOST_REFUSAL = "The dead have no part in cabals."  # hooks/ghosts.py's line


class Cabal(NamedTuple):
    """KBK tables.h struct cabal_type."""

    name: str
    who_name: str
    long_name: str
    hall: int
    item_vnum: int
    altar_vnum: int
    key_vnum: int
    max_members: int
    independent: bool
    status: bool
    induct: bool


# KBK tables.c 42-55. Row 0 is C's positional start: its TRUE and FALSE land in
# key_vnum and max_members, so it is not independent (handler.c is_same_cabal:
# two of no cabal are of the same one).
CABALS = (
    Cabal("", "", "", 3054, 1, 1, 1, 0, False, False, False),
    Cabal("ancient", "[ANCIENT] ", "Masters of Intrigue", 3804, 3801, 0, 0, 50, False, False, True),
    Cabal("knight", "[KNIGHT] ", "Knights of Thera", 4500, 4502, 0, 0, 50, False, False, True),
    Cabal("arcana", "[ARCANA] ", "Masters of the Five Magics", 5800, 5801, 0, 0, 50, False, False, True),
    Cabal("rager", "[RAGER] ", "Battleragers, Haters of Magic", 5706, 5701, 0, 0, 50, False, False, True),
    Cabal("outlaw", "[OUTLAW] ", "Outlaw, Barons of Chaos", 9900, 9902, 0, 0, 50, False, False, True),
    Cabal("empire", "[EMPIRE] ", "Empire, Subjugator of Nations", 3054, 8101, 0, 0, 50, False, False, True),
    Cabal("bounty", "[BOUNTY] ", "Bounty Hunters", 3054, 8800, 0, 0, 50, False, False, True),
    Cabal("sylvan", "[SYLVAN] ", "Sylvan Warders of the Glades", 3054, 8900, 0, 0, 50, False, False, True),
    Cabal("enforcer", "[ENFORCER] ", "Enforcers of Justice", 3054, 4521, 0, 0, 50, False, False, True),
)
NAMES = tuple(row.name for row in CABALS)

# KBK merc.h 1870-1887: who a cabal (or a hometown) takes, as bits.
ALIGN_G, ALIGN_N, ALIGN_E = 1, 2, 4
ETHOS_L, ETHOS_N, ETHOS_C = 1, 2, 4


class Restriction(NamedTuple):
    """KBK tables.h struct cabal_restr_type: the classes (KBK's class order,
    guild_table.json) and races (index 0 "null", then race_table.json's
    order) that may join, and the alignments and ethos (bits)."""

    classes: tuple[int, ...]
    races: tuple[int, ...]
    align: int
    ethos: int


# KBK tables.c 57-120. do_induct reads the alignment and the ethos, and
# print_cabal_info all of it.
RESTRICTIONS = (
    Restriction((0,) * 13, (0,) * 24, 0, 0),
    Restriction((1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1), (0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0), 4, 7),
    Restriction((1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1), (0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0), 1, 7),
    Restriction((0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0), (0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0), 7, 7),
    Restriction((1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0), (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0), 7, 7),
    Restriction((1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1), (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0), 7, 4),
    Restriction((1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1), (0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0), 4, 1),
    Restriction((1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1), (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0), 7, 7),
    Restriction((1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1), (0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0), 3, 6),
    Restriction((1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1), (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0), 7, 1),
)

# KBK tables.c 122-135: login, logout and entry ("%s": the member's name).
MESSAGES = (
    ("", "", ""),
    ("%s has joined the Hunt.", "%s has left from the Hunt.", "May the darkness conceal you."),
    ("The Code of Honor gleams as %s enters the Castle.", "Farewell %s, the crusades await your return.", "Greetings, brother Knight."),
    ("The Orb of Magic hums briefly as %s enters the lands.", "The crystal of power dims briefly as %s leaves the lands.", "Greetings, Master of Magic."),
    ("Greetings great warrior of the village!", "Farewell %s. May your strength return to us soon.", "Welcome, great warrior."),
    ("The encampment of Outlaws grows as %s enters the realm.", "%s disbands from the outlaw encampments for a while.", "Greetings, chaotic one."),
    ("Imperial power grows as %s enters our realm.", "Our conquest is yet assured though %s leaves us.", "Greetings, citizen."),
    ("%s has joined the watch.", "%s has left the watch.", "Hail, Hunter."),
    ("Welcome, %s, protector of the wilderness.", "The Grove will remain steadfast in your absence, %s.", "Nature welcomes you."),
    ("The law grows stronger with the arrival of %s.", "%s signs off from duty and leaves the chaotic streets.", "Greetings, Enforcer of the Law."),
)


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def row(cabal: str) -> Cabal:
    """cabal_table[cabal]; an unknown name reads as row 0."""
    return CABALS[number(cabal)]


def number(cabal: str | int) -> int:
    """KBK's number of a cabal (0: none)."""
    if isinstance(cabal, int):
        return cabal if 0 <= cabal < len(CABALS) else 0
    return NAMES.index(cabal) if cabal in NAMES else 0


def name(cabal: str | int) -> str:
    """The name of a cabal, from its number or its name ("": none)."""
    return NAMES[number(cabal)]


def lookup(text: str) -> str:
    """KBK lookup.c cabal_lookup 97-108: the first cabal whose name ``text``
    starts, case aside; "" for none (row 0's empty name matches nothing)."""
    if not text:
        return ""
    return next((cabal for cabal in NAMES[1:] if cabal.startswith(text.lower())), "")


def of(thing: Living | Room | Items) -> str:
    """The cabal of a character (``ch->cabal``), a room (``room->cabal``) or an
    object (``obj->pIndexData->cabal``): the one real lookup of the pack."""
    held = cast("Pc", thing).packs["kbk"]
    return name(cast("str | int", held.cabal))


def is_cabal(ch: Living) -> bool:
    """KBK handler.c is_cabal: one is in a cabal."""
    return bool(of(ch))


def same(ch: Living, victim: Living) -> bool:
    """KBK handler.c is_same_cabal 393-399. Row 0 is not independent: two
    of no cabal are of the same one, as in KBK."""
    if row(of(ch)).independent:
        return False
    return of(ch) == of(victim)


def set_cabal(ch: Living, cabal: str) -> None:
    """``ch->cabal = cabal``."""
    _state().char(ch).cabal = cabal


def empire_who(empire: int) -> str:
    """KBK empire_table[empire + 1].who_name."""
    return EMPIRE_TABLE[empire + 1][1] if EMPIRE_ANATH <= empire <= EMPIRE_IMM else ""


def is_leader(ch: Living) -> bool:
    """KBK ``ch->pcdata->induct == CABAL_LEADER``."""
    return not ch.is_npc() and cast("int", _state().char(ch).induct) == CABAL_LEADER


def is_heroimm(ch: Living) -> bool:
    """KBK merc.h IS_HEROIMM: the player flag heroimm."""
    return bool(ch.act & _state().flag(api.PlrFlag, "heroimm"))


def ghost_refused(ch: Living) -> bool:
    """A permanent ghost has no part in cabals: it is told so."""
    if not _state().is_permanent_ghost(ch):
        return False
    ch.send(GHOST_REFUSAL + "\n")
    return True


def is_cabal_item(obj: Items) -> bool:
    """KBK act_info.c isCabalItem 4433-4440: the item of one of the cabals."""
    return any(cabal.item_vnum == obj.vnum for cabal in CABALS[1:])


def item(cabal: str) -> Items | None:
    """The first object of the game that is ``cabal``'s item (KBK walks
    object_list from its start)."""
    vnum = row(cabal).item_vnum
    return next((obj for obj in instance.items.values() if obj.vnum == vnum), None)


def cabal_down(ch: Living, cabal: str, show: bool) -> bool:
    """KBK act_obj.c cabal_down_new 3281-3309: ``ch``'s cabal has lost its
    power when its item is carried by a mob that is not of ``cabal``. An
    immortal or a heroimm may go on (and is told so)."""
    obj = item(of(ch))
    carrier = _state().holder(obj) if obj is not None else None
    if carrier is None or not carrier.is_npc():
        return False
    if of(carrier) == cabal:
        return False
    if ch.is_immortal() or is_heroimm(ch):
        if show:
            ch.send("Your Cabal has no power but you can do that anyway.\n")
        return False
    if show:
        ch.send("You cannot find the Cabal power within you.\n")
    return True


def cabal_shudder(name: str) -> None:
    """KBK act_obj.c 3252 cabal_shudder: each one of the cabal feels it (KBK
    colours it red for a loss, green for a return; the colour is left out)."""
    for ch in reversed(list(instance.characters.values())):
        if of(ch) == name:
            ch.send("You feel a shudder in your Cabal power!\n")


def _saved_cabals() -> dict[str, str]:
    """Each saved player's name and cabal (KBK db.c 986 counts them at boot)."""
    found: dict[str, str] = {}
    root = settings.PLAYER_DIR
    if not os.path.isdir(root):
        return found
    for letter in sorted(os.listdir(root)):
        folder = os.path.join(root, letter)
        if letter == "dead" or not os.path.isdir(folder):
            continue
        for who in os.listdir(folder):
            path = os.path.join(folder, who, "player.json")
            try:
                with open(path, encoding="utf-8") as fp:
                    data = json.load(fp)
            except (OSError, ValueError):
                continue
            held = data.get("packs", {}).get("kbk", {}) if isinstance(data, dict) else {}
            found[who.lower()] = cast("str", held.get("cabal", "")) if isinstance(held, dict) else ""
    return found


def members(cabal: str) -> int:
    """KBK cabal_members[cabal]: the players of a cabal, those in the game as
    they are now and the others as saved."""
    found = _saved_cabals()
    for ch in instance.players.values():
        found[ch.true_name.lower()] = of(ch)  # its own name: a cloak or a disguise shows another
    return sum(1 for theirs in found.values() if cabal and theirs == cabal)


def group_skills(ch: Pc, cabal: str) -> list[str]:
    """The skills of ``cabal``'s group (const.c group_table) that ``ch``'s
    class may have below a hero's level + 1, as do_induct reads them."""
    group = const.group_table.get(cabal)
    if group is None:
        return []
    found = []
    for spell in group.spells:
        if not spell:
            break
        skill = const.skill_table.get(spell)
        if skill is None:
            continue
        guild = ch.guild if ch.guild is not None else const.guild_table["warrior"]
        if guild.level_of(skill) < LEVEL_HERO + 1:
            found.append(spell)
    return found


def take_powers(ch: Pc, cabal: str) -> None:
    """KBK act_wiz.c 586-598 and morecabal.c easy_uninduct 46-70: a cabal's
    skills leave. KBK marks each learned one -2 and group_remove then sets
    it to 0: here it is forgotten."""
    for spell in group_skills(ch, cabal):
        if ch.learned.get(spell, 0) > 0:
            ch.learned.pop(spell, None)
    ch.group_remove(cabal)


def give_powers(ch: Pc, cabal: str) -> None:
    """KBK act_wiz.c 703-715: the cabal's group, each of its skills at 70%."""
    ch.group_add(cabal, False)
    for spell in group_skills(ch, cabal):
        ch.learned[spell] = 70


def easy_uninduct(ch: Living) -> None:
    """KBK morecabal.c easy_uninduct 46-70: out of one's cabal, without a word."""
    cabal = of(ch)
    if not cabal or ch.is_npc():
        return
    take_powers(cast("Pc", ch), cabal)
    set_cabal(ch, "")


def add_history(ch: Living | None, victim: Living, text: str) -> None:
    """KBK act_wiz.c add_history 6376-6402: a line of a player's history,
    by ``ch`` (None: "AUTO"), with the time and the hours played."""
    if victim.is_npc():
        return
    player = cast("Pc", victim)
    hours = int((player.played + merc.current_time - player.logon) // 3600)
    stamp = "Added by %s (%s at %d hours)\n" % (ch.name if ch is not None else "AUTO", time.ctime(merc.current_time), hours)
    held = _state().char(victim)
    held.history = held.history + stamp + text + "\n"


def set_extitle(ch: Living, title: str) -> None:
    """KBK act_info.c set_extitle 3603-3625: a space before it, unless it
    starts with a mark of punctuation."""
    if ch.is_npc():
        return
    _state().char(ch).extitle = title if title[:1] in (".", ",", "!", "?") else " " + title


def guardian(cabal: str) -> Living | None:
    """KBK tracerah.c get_cabal_guardian 40-47: the first inner guardian mob
    of ``cabal`` in char_list."""
    state = _state()
    return next((ch for ch in state.characters() if ch.is_npc() and of(ch) == cabal and state.cabal_guard(ch)), None)


def guardian_says(cabal: str, text: str) -> None:
    """KBK's ``do_cb(guardian, text)`` (comm.c announce_login, bounty.c
    bounty_cb): the cabal's guardian speaks on its channel, if it lives."""
    mob = guardian(cabal)
    if mob is not None:
        mob.do_cb(text)  # ty: ignore[missing-attribute] commands/cmds_info_comm.py registers do_cb, which the engine binds onto Living


def announce(ch: Living, logout: bool) -> None:
    """KBK comm.c announce_login 3239-3257 and announce_logout 3259-3277: the
    cabal's guardian tells the cabal that a member came or went."""
    cabal = of(ch)
    if not cabal or ch.is_immortal():
        return
    message = MESSAGES[number(cabal)][1 if logout else 0]
    mob = guardian(cabal)
    if mob is not None:
        mob.do_cb(message % _state().original_name(ch) if "%s" in message else message)  # ty: ignore[missing-attribute] as in guardian_says


def report_cabal_items(ch: Living, argument: str) -> None:
    """KBK extra.c report_cabal_items 3947-4040: a member who asks "which
    items" or "where is" near its cabal's guardian is told what it holds,
    or who carries the cabal's item."""
    if "which items" in argument or "Which items" in argument:
        if not of(ch) and not ch.is_immortal():
            return
        found = afound = False
        speaker: Living | None = None
        text = ""
        for gch in _state().people(ch.in_room):
            if not _state().cabal_guard(gch):
                continue
            if of(ch) != of(gch) and not ch.is_immortal():
                continue
            text = "I hold "
            total = 0
            carrying = _state().carrying(gch)
            for at, obj in enumerate(carrying):
                if obj.vnum and is_cabal_item(obj):
                    total += 1
                    found = True
                    if at + 1 < len(carrying):
                        text += "%s, " % obj.short_descr
                    elif total == 1:
                        text += "%s." % obj.short_descr
                    else:
                        text += "and %s." % obj.short_descr
            speaker = cast("Living", gch)
            if not found:
                text += "nothing."
            afound = True
        if afound and speaker is not None:
            speaker.do_say(text)
        return
    if "where is" in argument or "Where is" in argument:
        if not of(ch) and not ch.is_immortal():
            return
        speaker = None
        for gch in _state().people(ch.in_room):
            if _state().cabal_guard(gch) and (of(ch) == of(gch) or ch.is_immortal()):
                speaker = gch
        if speaker is None:
            return
        for obj in reversed(list(instance.items.values())):  # KBK object_list: the newest first
            carrier = _state().holder(obj)
            if obj.vnum and of(obj) and of(obj) == of(speaker) and carrier is not None:
                who = cast("Npc", carrier).short_descr if carrier.is_npc() else carrier.name
                text = "%s is carried by %s." % (obj.short_descr, who)
                speaker.do_say(text[:1].upper() + text[1:])
                return



# --- where the cabal items are, over a reboot --------------------------------------------------

CABAL_ITEMS_FILE = "citems.txt"  # KBK merc.h 3466, in the system folder


def _cabal_items_path() -> str:
    return os.path.join(settings.SYSTEM_DIR, CABAL_ITEMS_FILE)


def save_cabal_items() -> None:
    """KBK act_obj.c save_cabal_items 4065-4081: for each cabal, each copy
    of its item in the game (object_list: the newest first), a line of the
    cabal's number and the vnum of the cabal guardian mob that carries it
    (0: anywhere else); then -1."""
    from rom24 import atomic_file

    state = _state()
    lines = []
    for number in range(1, len(CABALS)):
        for obj in reversed(list(instance.items.values())):
            if obj.vnum != CABALS[number].item_vnum:
                continue
            holder = obj.environment
            mob = cast("Npc", holder) if holder is not None and holder.is_living else None  # Npc: tested below
            guard = mob is not None and mob.is_npc() and state.cabal_guard(mob)
            lines.append("%i %li\n" % (number, mob.vnum if mob is not None and guard else 0))
    atomic_file.write_text(_cabal_items_path(), "".join(lines) + "-1")


def load_cabal_items() -> None:
    """KBK db.c load_cabal_items 2094-2120, at the boot: each line makes the
    cabal's item again. KBK hands it to each mob of the line's vnum in turn
    (0: each guardian of that cabal), so the last one in char_list (the
    oldest) keeps it. One that no mob takes KBK leaves nowhere: here it is
    not kept. A file without its -1 ends where it ends."""
    from rom24 import object_creator

    path = _cabal_items_path()
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as fp:
        numbers = [int(word) for word in fp.read().split() if word.lstrip("-").isdigit()]
    state = _state()
    walk = list(reversed(list(instance.characters.values())))  # KBK's char_list: the newest first
    for inum, vnum in zip(numbers[0::2], numbers[1::2], strict=False):
        if inum == -1:
            break
        if not 0 < inum < len(CABALS) or CABALS[inum].item_vnum not in instance.item_templates:
            continue
        if vnum:
            takers = [mob for mob in walk if mob.is_npc() and cast("Npc", mob).vnum == vnum]
        else:
            takers = [mob for mob in walk if mob.is_npc() and of(mob) == NAMES[inum] and state.cabal_guard(mob)]
        if takers:
            takers[-1].put(object_creator.create_item(instance.item_templates[CABALS[inum].item_vnum], 0))


_ALIGN_WORDS = ("none", "good", "neutral", "good/neutral", "evil", "good/evil", "neutral/evil", "any")
_ETHOS_WORDS = ("none", "lawful", "neutral", "lawful/neutral", "chaotic", "lawful/chaotic", "neutral/chaotic", "any")


def print_cabal_info() -> None:
    """KBK db.c printCabalInfo 5584-5681: each cabal's long name, the races
    and classes it takes, its alignments and ethos and its powers (the group
    of its name), in cinfo.txt. KBK writes it in the folder it runs in; here
    it is in the system folder. A cabal with no group has no powers (KBK
    reads before its table)."""
    from rom24 import atomic_file

    tables = api.pack_module("kbk/lib/creation_helpers.py")
    text = []
    for number in range(1, len(CABALS)):
        cabal, restr = CABALS[number], RESTRICTIONS[number]
        text.append("%s------------------------\n" % cabal.name)
        text.append("Long Name: %s\n" % cabal.long_name)
        races = ("null race" if r == 0 else tables.RACES[r] for r, ok in enumerate(restr.races) if ok)
        text.append("Races Allowed: %s\n" % "".join(race + " " for race in races))
        text.append("Classes Allowed: %s\n" % "".join(tables.CLASSES[c] + " " for c, ok in enumerate(restr.classes) if ok))
        text.append("Align: %s\n" % (_ALIGN_WORDS[restr.align] if 0 <= restr.align < 8 else "error"))
        text.append("Ethos: %s\n" % (_ETHOS_WORDS[restr.ethos] if 0 <= restr.ethos < 8 else "error"))
        group = const.group_table.get(cabal.name)
        powers = [spell for spell in group.spells if spell] if group is not None else []
        text.append("Powers: %s\n\n\n" % "".join(power + " " for power in powers))
    atomic_file.write_text(os.path.join(settings.SYSTEM_DIR, "cinfo.txt"), "".join(text))
