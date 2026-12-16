"""KBK bounty.c: the bounty cabal's ranks (tables.c bounty_table), its log,
its book of bounties, its channel, and the claim of a bounty at a player's
death (fight.c raw_kill_new 4134-4135 calls pay_bounty).

KBK keeps its bounties in an SQL table (bounties: amount, placer, victim,
time); here they are a JSON file, ``bounties.json``, in the system folder,
with the same four columns. KBK's log is ``bounties.txt`` there too.

Shared with commands/cabals_bounty.py and spells/cabals_bounty_spells.py:
they reach this file with ``api.pack_module("kbk/hooks/cabals_bounty.py")``.

A ghost has no part in the cabals (hooks/ghosts.py): it neither claims a
bounty nor gives one up.
"""

from __future__ import annotations

import json
import logging
import os
import time
from typing import TYPE_CHECKING, NamedTuple, cast

from rom24 import api, atomic_file, const, handler_game, merc, settings

if TYPE_CHECKING:
    import types

    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)

EMPIRE_SLEADER = 4  # KBK merc.h 763
LEVEL_HERO = 51  # KBK merc.h 199
# KBK merc.h WIZ_CABAL (U): wiznet's cabal news.
WIZ_CABAL = api.flag(api.WizFlag, "cabal", 1 << 20)


class Rank(NamedTuple):
    """KBK tables.h struct bounty_type."""

    rank_name: str
    rank_extitle: str
    credits_required: int


# KBK tables.c 1016-1023.
BOUNTY_TABLE = (
    Rank("neophyte", "Neophyte Hunter", 0),
    Rank("hunter", "Veteran Hunter", 200),
    Rank("master", "Master Hunter", 500),
    Rank("sensei", "Elder Sensei of the Hunters", 1000),
)


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _cabals() -> types.ModuleType:
    return api.pack_module("kbk/lib/cabals_helpers.py")


# --- the log and the book -----------------------------------------------------------


def bounty_log(text: str) -> None:
    """KBK bounty.c bounty_log 40-54: a line with ctime's date."""
    path = os.path.join(settings.SYSTEM_DIR, "bounties.txt")
    try:
        os.makedirs(settings.SYSTEM_DIR, exist_ok=True)
        with open(path, "a", encoding="utf-8") as fp:
            fp.write("%s :: %s\n" % (time.ctime(merc.current_time), text))
    except OSError:
        logger.exception("bounty_log: cannot write %s", path)


def _book_path() -> str:
    return os.path.join(settings.SYSTEM_DIR, "bounties.json")


def book() -> list[list[int | str]]:
    """The rows of KBK's table bounties: [amount, placer, victim, time], in
    the order they were written."""
    try:
        with open(_book_path(), encoding="utf-8") as fp:
            rows = json.load(fp)
    except (OSError, ValueError):
        return []
    return cast("list[list[int | str]]", rows) if isinstance(rows, list) else []


def write_book(rows: list[list[int | str]]) -> None:
    atomic_file.write_json(_book_path(), rows)


def forget(victim_name: str) -> None:
    """``DELETE FROM bounties WHERE victim='%s'``."""
    write_book([row for row in book() if row[2] != victim_name])


def record_bounty(ch: Living, victim: Living, amount: int) -> None:
    """KBK bounty.c record_bounty 225-262: a new row, or more gold on the
    row of that victim."""
    name = _state().original_name(victim)
    logger.info("Recording bounty on %s for %d gold.", name, amount)
    rows = book()
    found = [row for row in rows if row[2] == name]
    logger.info("Rows: %d", len(found))
    if not found:
        rows.append([amount, _state().original_name(ch), name, int(merc.current_time)])
    else:
        for row in found:
            row[0] = cast("int", row[0]) + amount
    write_book(rows)


# --- the channel and the ranks -------------------------------------------------------


def bounty_cb(text: str) -> None:
    """KBK bounty.c bounty_cb 137-143: the guild's guardian says it on the
    cabal channel (lib/cabals_helpers.py guardian_says)."""
    _cabals().guardian_says("bounty", text)


def bounty_credit(ch: Living, credit: int) -> None:
    """KBK bounty.c bounty_credit 97-135: credits for a kill, and each rank
    they reach: its title, its group, and its skills at 70%. KBK's last rank
    lists only "" in its group (const.c 10568), which skill_lookup cannot
    find: it is skipped."""
    if ch.is_npc():
        return
    pc = cast("Pc", ch)
    mine = _state().char(ch)
    old_credit = cast("int", mine.bounty_credits)
    ch.send("You receive %i bounty credits for your kill!\n" % credit)
    mine.bounty_credits = old_credit + credit
    for rank in BOUNTY_TABLE[1:]:
        if mine.bounty_credits >= rank.credits_required and old_credit < rank.credits_required:
            ch.send("You gain a title within the Bounty Guild, advancing to %s!\n" % rank.rank_extitle)
            _cabals().set_extitle(ch, ", %s" % rank.rank_extitle)
            pc.group_add(rank.rank_name, False)
            bounty_cb("%s has advanced to the position of %s." % (ch.name, rank.rank_extitle))
            bounty_log("%s advances to %s." % (ch.name, rank.rank_extitle))
            group = const.group_table.get(rank.rank_name)
            for spell in group.spells if group is not None else ():
                if not spell:
                    break
                skill = const.skill_table.get(spell)
                if skill is None:
                    continue
                guild = pc.guild if pc.guild is not None else const.guild_table["warrior"]
                if guild.level_of(skill) >= LEVEL_HERO + 1:
                    continue
                pc.learned[skill.name] = 70
                ch.send("The bounty guildmaster teaches you %s.\n" % skill.name)


def urange(low: int, value: int, high: int) -> int:
    """KBK merc.h URANGE."""
    return low if value < low else high if value > high else value


def pay_bounty(ch: Living, victim: Living) -> None:
    """KBK bounty.c pay_bounty 264-303: a hunter of the bounty cabal who kills
    one with a bounty on his life claims it. ``ch`` is the killer."""
    cabals, state = _cabals(), _state()
    theirs = state.char(victim)
    if not theirs.bounty or cabals.of(ch) != "bounty":
        return
    if state.is_permanent_ghost(ch) or state.is_permanent_ghost(victim):
        return  # the dead have no part in cabals
    bounty = cast("int", theirs.bounty)
    ch.send("You claim the bounty on %s's life, receiving %d gold!\n" % (victim.name, bounty))
    ch.gold += bounty
    credit = urange(3, bounty // 5000, 10)
    if cabals.number(cabals.of(victim)) > 0:
        credit = int(credit * 1.6)
    if theirs.induct or theirs.empire > EMPIRE_SLEADER:
        credit *= 2
    if bounty > 9999:
        ch.send("Wow, what a kill you bagged!\n")
        credit = min(credit, 25)
    credit = urange(3, credit, 30)
    news = "%s collects the %d gold bounty on %s." % (ch.name, bounty, victim.name)
    handler_game.wiznet(news, None, None, WIZ_CABAL, 0, 0)
    bounty_cb("%s has collected the %d gold bounty on the life of %s." % (ch.name, bounty, state.original_name(victim)))
    bounty_credit(ch, credit)
    bounty_log(news)
    theirs.bounty = 0
    if cabals.of(victim) == "bounty" and theirs.bounty_credits:
        lost = urange(2, credit, 5)
        victim.send("The guild takes %i of your credits to pay %s.\n" % (lost, ch.name))
        theirs.bounty_credits -= urange(0, lost, 5)
    forget(state.original_name(victim))


@api.hook(api.hooks.character_dead)
def claim_bounty(victim: Living, killer: Living) -> None:
    """KBK fight.c raw_kill_new 4134-4135: after the corpse, a player who
    kills another player claims the bounty."""
    if killer is None or killer.is_npc() or victim.is_npc() or victim is killer:
        return
    pay_bounty(killer, victim)
