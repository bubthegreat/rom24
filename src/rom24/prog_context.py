"""The curated handle a prog receives.

``Ctx`` is the ONLY world surface exposed to prog code. Its method set is the
guardrail: progs act through these helpers rather than reaching into engine
internals. Keep additions deliberate and safe.
"""
from __future__ import annotations

import logging

# typing.cast, not a bare cast: Ctx.cast (a spell) is a method here.
import typing
from typing import TYPE_CHECKING

# handler_game is imported inside Ctx.act: a top-level import closed the
# cycle prog_context -> handler_game -> ... -> area_loader_json ->
# prog_triggers, which imports Ctx from here before it exists.
from rom24 import game_utils, merc

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)


class Ctx:
    """The handle a prog gets: the reacting mob, the actor, the victim, the argument text, the room
    and the object of the event (any may be None), with the helpers that a prog may use."""
    mob: Npc | None
    actor: Living | None
    victim: Living | None
    arg: str
    room: Room | None
    obj: Items | None

    def __init__(
        self,
        mob: Npc | None = None,
        actor: Living | None = None,
        victim: Living | None = None,
        arg: str | None = "",
        room: Room | None = None,
        obj: Items | None = None,
    ) -> None:
        self.mob = mob        # the entity reacting (None for room-only triggers)
        self.actor = actor    # who caused the event (speaker / enterer / killer)
        self.victim = victim
        self.arg = arg or ""
        self.room = room
        self.obj = obj        # the object involved (give trigger)

    # --- output -----------------------------------------------------------
    def say(self, text: str) -> None:
        """The reacting mob says something to the room."""
        if self.mob is not None:
            self.mob.do_say(text)

    def act(self, fmt: str, target: Living | Items | str | None = None) -> None:
        """Emit an act() message from the reacting mob (or the actor)."""
        from rom24 import handler_game

        who = self.mob if self.mob is not None else self.actor
        if who is None:
            return
        handler_game.act(fmt, who, None, target if target is not None else self.actor, merc.TO_ROOM)

    def send(self, text: str) -> None:
        """Send a line directly to the actor."""
        if self.actor is not None:
            self.actor.send(text if text.endswith("\n") else text + "\n")

    # --- helpers ----------------------------------------------------------
    def rand(self, low: int, high: int) -> int:
        """A random whole number from ``low`` to ``high``, both included."""
        return game_utils.number_range(low, high)

    def cast(self, spell_name: str, target: Living | None = None) -> None:
        """Best-effort cast of a named spell from the mob at a target."""
        from rom24 import const

        skill = const.skill_table.get(spell_name)
        if skill is None or not getattr(skill, "spell_fun", None):
            logger.warning("Prog cast: unknown spell %r", spell_name)
            return
        caster = self.mob if self.mob is not None else self.actor
        victim = target if target is not None else self.actor
        try:
            # Every trigger's Ctx has a mob or an actor (prog_triggers.py).
            # Reading .level on None raised this same error, logged below.
            if caster is None:
                raise AttributeError("Prog cast: no mob and no actor")
            # A truthy spell_fun is a spell: None is spell_null, SPELL_FUN_NULL
            # is falsy, and read_tables never builds a skill with the "NULL" text.
            typing.cast("SpellFun", skill.spell_fun)(spell_name, caster.level, caster, victim, merc.TARGET_CHAR)
        except Exception:
            logger.exception("Prog cast failed for %r", spell_name)

    def damage(self, target: Living | None, amount: int) -> None:
        """Deal untyped damage from the mob to a target."""
        from rom24 import fight

        source = self.mob if self.mob is not None else self.actor
        if source is None or target is None:
            return
        try:
            fight.damage(source, target, amount, merc.TYPE_UNDEFINED, merc.DAM_NONE, True)
        except Exception:
            logger.exception("Prog damage failed")
