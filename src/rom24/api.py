"""Stable ctx-style API for commands and spells (and, later, progs).

A command/spell file imports ONLY ``from rom24 import api``. Behavior goes
through a per-call ``ctx`` handle; registration and constants come from this
module. This is the curated, stable surface a content-pack author writes
against — engine internals can change behind it.

- ``@api.command(name, pos=..., level=..., aliases=(...))`` registers a
  ``def do_x(ctx): ...`` command.
- ``api.channel(name, off=...)`` adds a channel such as gossip.
- ``@api.spell(name, ...)`` registers a ``def spell_x(ctx): ...`` spell.
- ``api.POS_FIGHTING`` etc. re-export every ``merc`` constant; ``api.merc`` is
  the full module.
- ``ctx.engine`` is an explicit ESCAPE HATCH exposing raw engine modules for
  anything not yet wrapped. It is deliberately UNSTABLE; prefer ``ctx`` methods.
- ``api.pack_module("mypack/lib/helpers.py")``: a pack's shared code, the module of
  another of its files, as it is now (see pack_module).
"""

from __future__ import annotations

# typing.cast, not a bare cast: BaseCtx.cast (a spell) is a ctx method.
import copy
import types
import typing
from typing import TYPE_CHECKING

from rom24 import (
    channels,
    const,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_item,
    handler_magic,
    instance,
    interp,
    merc,
    object_creator,
    prog_triggers,
    registry,
    special as _special,
    state_checks,
)

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import Protocol, TypeVar

    from rom24.const import Row, SpellFun
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.interp import DoFun
    from rom24.living import Living

    # The loop below copies these onto api at run time; ty cannot follow it.
    from rom24.merc import *  # noqa: F403 the type checker's view of the loop below
    from rom24.registry import Kind

    class CommandFunc(Protocol):
        """A ctx-style command: ``def do_x(ctx: api.CommandCtx) -> None``."""

        __name__: str

        def __call__(self, ctx: CommandCtx, /) -> None:
            """Run the command with its context ``ctx`` (the caller, and the rest of the typed line)."""
            ...

    class SpecialFunc(Protocol):
        """A mob's special procedure: True when it did something, so the mob
        does nothing more at this turn."""

        def __call__(self, mob: Npc, /) -> bool | None:
            """Run the special procedure for ``mob``. Return True if it did something, so the mob does nothing
            more."""
            ...

    class SpellFunc(Protocol):
        """A ctx-style spell: ``def spell_x(ctx: api.SpellCtx) -> None``."""

        __name__: str

        def __call__(self, ctx: SpellCtx, /) -> None:
            """Cast the spell with its context ``ctx`` (the caster, the level and the target)."""
            ...

    # register, command and spell give back the function they were handed,
    # so its own signature (and name) stays visible to the type checker.
    _CommandF = TypeVar("_CommandF", bound=CommandFunc)
    _SpellF = TypeVar("_SpellF", bound=SpellFunc)
    _SpecialF = TypeVar("_SpecialF", bound=SpecialFunc)

# Re-export every public merc constant onto this module (api.POS_FIGHTING, ...).
for _name in dir(merc):
    if not _name.startswith("_"):
        globals()[_name] = getattr(merc, _name)

# What a pack may listen to or decide: @api.hook(api.hooks.character_died).
from rom24 import hooks as hooks  # noqa: E402 after the merc loop above

# Who may hear a channel (api.channel's scope): those in the speaker's area.
from rom24.channels import same_area as same_area  # noqa: E402 as above

# The bases of a race and of a class: a pack's subclass says how it plays.
from rom24.const import Guild as Guild, PcRace as PcRace, Race as Race  # noqa: E402 as above

# A pack's place to wear things: api.wear_slot("badge", BADGE, "<pinned on>  ", "You pin it on.").
# Other words for one of stock's: api.wear_label("waist", "<girt about waist>  ").
from rom24.equipment import wear_label as wear_label, wear_slot as wear_slot  # noqa: E402 as above

# The flag families, and flag() for a pack's own.
from rom24.flags import (  # noqa: E402 as above
    ActFlag as ActFlag,
    AffectFlag as AffectFlag,
    CommFlag as CommFlag,
    ContainerFlag as ContainerFlag,
    ExitFlag as ExitFlag,
    ExtraFlag as ExtraFlag,
    FormFlag as FormFlag,
    FurnitureFlag as FurnitureFlag,
    GateFlag as GateFlag,
    ImmFlag as ImmFlag,
    OffFlag as OffFlag,
    PartFlag as PartFlag,
    PlrFlag as PlrFlag,
    RoomFlag as RoomFlag,
    WeaponFlag as WeaponFlag,
    WearFlag as WearFlag,
    WizFlag as WizFlag,
    flag as flag,
)
from rom24.hooks import hook as hook  # noqa: E402 as above

# missing(who, lines): tell the load report what a pack names and nothing has.
from rom24.loading import missing as missing  # noqa: E402 as above

# What a mob or a room does when something happens near it.
from rom24.prog_triggers import (  # noqa: E402 as above
    on_attack as on_attack,
    on_brandish as on_brandish,
    on_death as on_death,
    on_drop as on_drop,
    on_entry as on_entry,
    on_fight as on_fight,
    on_get as on_get,
    on_give as on_give,
    on_greet as on_greet,
    on_invoke as on_invoke,
    on_move as on_move,
    on_pulse as on_pulse,
    on_quaff as on_quaff,
    on_random as on_random,
    on_recite as on_recite,
    on_remove as on_remove,
    on_sacrifice as on_sacrifice,
    on_sit as on_sit,
    on_speech as on_speech,
    on_wear as on_wear,
)

# A pack's own data on a player, an area, a room, a mob or an object.
from rom24.sections import Section as Section, section as section  # noqa: E402 as above

# Spell slot helper (api.SLOT(n)).
SLOT = const.SLOT


def pack_module(source: str) -> types.ModuleType:
    """A pack's shared code: the loaded module of one of its files, named as
    the load report names it, "mypack/lib/helpers.py".

    Pack files cannot import each other: each is loaded on its own, and a
    reload loads it again. Ask for the module each time you use it, in the
    function that uses it, and never keep it in a module variable. A reload
    of the pack then gives every caller the new code at once:

        def spell_glimmer(ctx):
            helpers = api.pack_module("mypack/lib/helpers.py")
            helpers.dazzle(ctx.ch, ctx.target, ctx.level)

    A pack keeps such helpers in a folder that its pack.json names first in
    ``code_dirs`` ("lib"), so that they are loaded before the files that
    use them while those load. A helper file registers nothing, and keeps
    no state of its own (see rom24.registry). LookupError when the file is
    not loaded."""
    return registry.module_of(source)


class _Engine:
    """Raw engine modules. UNSTABLE escape hatch — prefer ctx.* methods."""

    merc = merc
    fight = fight
    handler_game = handler_game
    state_checks = state_checks
    instance = instance
    const = const
    game_utils = game_utils
    handler_magic = handler_magic
    object_creator = object_creator
    handler_ch = handler_ch
    handler_item = handler_item
    prog_triggers = prog_triggers


class BaseCtx:
    """Behavior shared by CommandCtx and SpellCtx."""

    ch: Living  # who runs the command, or casts the spell (a Pc or an Npc)
    engine: type[_Engine]

    def __init__(self, ch: Living) -> None:
        self.ch = ch
        self.engine = _Engine

    @property
    def room(self) -> Room | None:
        """The room that ``ch`` is in, or None."""
        return self.ch.in_room

    @property
    def fighting(self) -> Living | None:
        """Whom ``ch`` is fighting, or None."""
        return self.ch.fighting

    # --- output ---
    def send(self, text: str) -> None:
        """Send ``text`` to ``ch``, with a newline added at the end if it has none."""
        self.ch.send(text if text.endswith("\n") else text + "\n")

    # act()'s arguments, as in stock act_new (comm.c): arg1 fills $t (text)
    # and $p (an object); arg2 fills $T, $N/$E/$M/$S (a character), $P and $d.
    def act(
        self,
        fmt: str,
        arg1: Items | str | None = None,
        arg2: Living | Items | str | None = None,
        to: int = merc.TO_ROOM,
    ) -> None:
        """Show a message with stock's act (comm.c act_new): ``fmt`` has $-codes ($n the actor, $t, $T, $N, $p...),
        and ``arg1`` and ``arg2`` fill them.
        ``to`` is who gets it: TO_ROOM (the default: the room, not ``ch``), TO_CHAR, TO_VICT or TO_NOTVICT."""
        handler_game.act(fmt, self.ch, arg1, arg2, to)

    def to_char(self, fmt: str, arg1: Items | str | None = None, arg2: Living | Items | str | None = None) -> None:
        """Show ``fmt`` to ``ch`` only (act() with TO_CHAR)."""
        handler_game.act(fmt, self.ch, arg1, arg2, merc.TO_CHAR)

    def to_room(self, fmt: str, arg1: Items | str | None = None, arg2: Living | Items | str | None = None) -> None:
        """Show ``fmt`` to the others in the room, not ``ch`` (act() with TO_ROOM)."""
        handler_game.act(fmt, self.ch, arg1, arg2, merc.TO_ROOM)

    # --- lookup ---
    def char_in_room(self, name: str) -> Living | None:
        """Find a character in the room of ``ch`` by name ("2.orc" is the second) that ``ch`` can see. None if
        there is none."""
        return self.ch.get_char_room(name)

    def char_world(self, name: str) -> Living | None:
        """Find a character anywhere in the world by name that ``ch`` can see. None if there is none."""
        return self.ch.get_char_world(name)

    def mob_proto(self, vnum: int) -> Npc | None:
        """The mob template for ``vnum`` (not a live mob), or None."""
        return instance.npc_templates.get(vnum)

    def obj_proto(self, vnum: int) -> Items | None:
        """The item template for ``vnum`` (not a live item), or None."""
        return instance.item_templates.get(vnum)

    def room_at(self, vnum: int) -> Room | None:
        """The first room that has ``vnum``, or None if none is loaded."""
        ids = instance.instances_by_room.get(vnum)
        return instance.rooms[ids[0]] if ids else None

    # --- combat ---
    # dt is a skill's name ("bash", ctx.sn) or a TYPE_* number (fight.damage).
    def damage(
        self,
        victim: Living,
        amount: int,
        dt: str | int = merc.TYPE_UNDEFINED,
        dam_type: int = merc.DAM_NONE,
        show: bool = True,
    ) -> bool:
        """``ch`` hurts ``victim`` for ``amount`` (stock fight.c damage; a pack may change it). ``dt`` is a skill's
        name or a TYPE_* number, ``dam_type`` a DAM_* number, and ``show`` says whether to show the blow.
        Returns True if the blow did harm, and False if it did not (victim dead or safe, parried or dodged, or 0
        damage)."""
        return fight.damage(self.ch, victim, amount, dt, dam_type, show)

    def multi_hit(self, victim: Living, dt: str | int = merc.TYPE_UNDEFINED) -> None:
        """``ch`` hits ``victim`` with a full round of blows (stock fight.c multi_hit). ``dt`` is a skill's name or
        a TYPE_* number."""
        return fight.multi_hit(self.ch, victim, dt)

    def kill(self, victim: Living) -> None:
        """``ch`` starts a normal attack on ``victim``. It does the same as multi_hit with no skill named."""
        return fight.multi_hit(self.ch, victim, merc.TYPE_UNDEFINED)

    def is_safe(self, victim: Living) -> bool:
        """May ``ch`` not attack ``victim`` (stock fight.c is_safe)? True tells ``ch`` why. A pack may add rules
        (hooks.is_safe)."""
        return fight.is_safe(self.ch, victim)

    def check_killer(self, victim: Living) -> None:
        """Make ``ch`` a killer if it attacked a victim that it should not have (stock fight.c check_killer)."""
        return fight.check_killer(self.ch, victim)

    # --- skills ---
    def skill(self, name: str) -> int:
        """``ch``'s skill in percent for the skill ``name`` (0 if it is unknown or not learned)."""
        return self.ch.get_skill(name)

    def improve(self, name: str, success: bool, mult: int = 1) -> None:
        """Let a player have a chance to learn ``name`` from use. ``success``: it worked. ``mult``: how many times
        harder to learn. Mobs do not learn."""
        if self.ch.is_pc:
            typing.cast("Pc", self.ch).check_improve(name, success, mult)  # Pc: is_pc above (see Living.is_npc)

    def skill_beats(self, name: str) -> int:
        """The lag in beats that skill ``name`` costs, from skill_table."""
        return const.skill_table[name].beats

    def skill_level(self, name: str) -> int:
        """The level at which ``ch``'s class gets skill ``name``. Only for a player: a mob has no class and raises
        AttributeError."""
        return self.ch.guild.level_of(const.skill_table[name])  # ty: ignore[missing-union-attribute] the callers (do_bash, do_kick) test is_npc() first, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); an Npc has none, and its None raises AttributeError, as before

    def cast(self, spell_name: str, target: Living | None = None) -> None:
        """``ch`` casts the spell ``spell_name`` at ``target`` (``ch`` if None), at ``ch``'s own level, with no
        mana or skill check.
        Does nothing for a name that is no spell."""
        sk = const.skill_table.get(spell_name)
        if sk and getattr(sk, "spell_fun", None):
            # A truthy spell_fun is a spell: None is spell_null, SPELL_FUN_NULL
            # is falsy, and read_tables never builds a skill with the "NULL" text.
            typing.cast("SpellFun", sk.spell_fun)(
                spell_name, self.ch.level, self.ch, target or self.ch, merc.TARGET_CHAR
            )

    # --- timing ---
    def wait(self, beats: int, what: str = "") -> None:
        """Wait before the next command. ``what``: the skill's or the
        command's name, so a pack may change it (hooks.wait_pulses)."""
        state_checks.WAIT_STATE(self.ch, beats, what)

    def daze(self, victim: Living, beats: int, what: str = "") -> None:
        """``victim`` is dazed for ``beats`` pulses (stock merc.h DAZE_STATE). ``what`` names the skill, so a pack
        may change it (hooks.daze_pulses)."""
        state_checks.DAZE_STATE(victim, beats, what)

    # --- rng ---
    def rand(self, low: int, high: int) -> int:
        """A random whole number from ``low`` to ``high``, both included (stock db.c number_range)."""
        return game_utils.number_range(low, high)

    def percent(self) -> int:
        """Stock number_percent(): 1..100 (db.c 2979-2986)."""
        return game_utils.number_percent()

    def dice(self, number: int, size: int) -> int:
        """The sum of ``number`` dice of ``size`` sides (stock db.c dice)."""
        return game_utils.dice(number, size)


class CommandCtx(BaseCtx):
    """The ctx of a command: ``ch`` is who types it, and ``arg`` is what they typed after the command's name.
    Read it with ``word()`` or ``rest``."""

    arg: str  # the argument not read yet

    def __init__(self, ch: Living, argument: str | None) -> None:
        super().__init__(ch)
        self.arg = argument or ""

    def word(self) -> str:
        """Pop and return the next word of the argument (mutates ctx.arg)."""
        rest, word = game_utils.read_word(self.arg)
        self.arg = rest
        return word

    @property
    def rest(self) -> str:
        """What is left of the argument, after the words already read with ``word()``."""
        return self.arg


class SpellCtx(BaseCtx):
    """The ctx of a spell: ``sn`` the spell, ``level`` the casting level, ``ch`` the caster, and ``target`` what it
    was cast at (see ``target_type``)."""

    sn: str  # the spell's name (a skill_table key)
    level: int  # the casting level
    # What do_cast / obj_cast_spell found (stock's vo): a character for
    # TARGET_CHAR, an object for TARGET_ITEM, None for TAR_IGNORE.
    # - A TAR_CHAR_* spell always gets a character. do_cast,
    #   obj_cast_spell, do_heal, special.py's spec_cast_* and the spells
    #   that call another spell each pass one. BaseCtx.cast passes
    #   `target or self.ch`.
    # - A TAR_OBJ_INV spell always gets an object (do_cast, obj_cast_spell).
    # - A TAR_OBJ_CHAR_* spell gets a character with TARGET_CHAR and an
    #   object with TARGET_ITEM.
    # Each core spell reads it through one cast for its kind (wave 7, Row 17).
    # Two gaps (backlog, "The two extension casts"):
    # - prog_context.Ctx.cast passes None when its prog has no actor and no
    #   target. The spell then raises AttributeError, and the prog's
    #   try/except logs it.
    # - BaseCtx.cast and Ctx.cast pass a character with TARGET_CHAR for any
    #   spell. A TAR_OBJ_* spell cast that way gets a character where it
    #   reads an object, and raises AttributeError. Nothing calls either
    #   cast today.
    target: Living | Items | None
    target_type: int  # TARGET_CHAR, TARGET_ITEM or TARGET_NONE (do_cast, obj_cast_spell)

    def __init__(self, sn: str, level: int, ch: Living, victim: Living | Items | None, target: int) -> None:
        super().__init__(ch)
        self.sn = sn
        self.level = level
        self.target = victim
        self.target_type = target

    def put_affect(self, target: Living | Items, paf: handler_game.AFFECT_DATA, join: bool = False) -> None:
        """Put the spell's affect on ``target`` (``join``: to what it has of
        it already). A pack may change it (hooks.spell_affects). ``paf`` itself
        stays as it is, so a spell may use it again."""
        for one in hooks.spell_affects(self.ch, self.sn, target, copy.deepcopy(paf)):
            if join and not target.is_item:
                typing.cast("Living", target).affect_join(one)  # Living: no item (is_item above)
            else:
                target.affect_add(one)

    def roll_damage(self, victim: Living, level: int, roll: Callable[[], int]) -> int:
        """The spell's damage before the save: ``roll()``, or what a pack
        makes of it (hooks.spell_damage)."""
        return hooks.spell_damage(self.ch, victim, self.sn, level, roll)


def _command_shim(func: CommandFunc) -> DoFun:
    """One ctx shim per command func (shared across all its registered names)."""
    shim = typing.cast("DoFun | None", getattr(func, "_ctx_shim", None))  # only this function sets _ctx_shim, to a shim
    if shim is None:

        def shim(ch: Living, argument: str) -> None:
            func(CommandCtx(ch, argument))

        # register_command binds do_fun onto Living by __name__ (ch.do_x); keep it.
        shim.__name__ = func.__name__
        shim.__doc__ = func.__doc__
        func._ctx_shim = shim  # ty: ignore[missing-attribute] the shim is cached on the function object itself (a def takes new attributes); CommandFunc declares only what every command has
    return shim


def register(
    name: str,
    func: _CommandF,
    *,
    pos: int,
    level: int = 0,
    log: int = merc.LOG_NORMAL,
    show: int = 1,
    default_arg: str | None = None,
    override: bool | None = False,
    before: str | None = None,
) -> _CommandF:
    """Register a ctx-style command under ONE name.

    Maps 1:1 to the old ``interp.register_command(interp.cmd_type(name, func,
    pos, level, log, show[, default_arg]))`` call, so a command with several
    names/aliases becomes one ``api.register(...)`` per original registration —
    preserving each name's exact position/level/log/show and any default_arg.
    ``override`` takes the place of another pack's command of that name
    (None: if there is one). ``before``: a prefix that fits both finds this
    command before that one.
    """
    shim = _command_shim(func)
    interp.register_command(interp.cmd_type(name, shim, pos, level, log, show, default_arg, before), override)
    return func


def command(
    name: str,
    *,
    pos: int,
    level: int = 0,
    log: int = merc.LOG_NORMAL,
    show: int = 1,
    aliases: tuple[str, ...] = (),
    override: bool = False,
    before: str | None = None,
) -> Callable[[_CommandF], _CommandF]:
    """Decorator sugar for register(): a primary name plus simple aliases."""

    def deco(func: _CommandF) -> _CommandF:
        register(name, func, pos=pos, level=level, log=log, show=show, override=override, before=before)
        for alias in aliases:
            register(alias, func, pos=pos, level=level, log=log, show=0, override=None if override else False)
        return func

    return deco


def channel(
    name: str,
    *,
    off: int,
    title: str | None = None,
    to_self: str | None = None,
    to_others: str | None = None,
    heard_at: int = merc.POS_SLEEPING,
    scope: Callable[[Living, Living], bool] | None = None,
    listed: str | None = None,
    pos: int = merc.POS_SLEEPING,
    level: int = 0,
    log: int = merc.LOG_NORMAL,
    show: int = 1,
    aliases: tuple[str, ...] = (),
    override: bool = False,
    before: str | None = None,
) -> channels.Channel:
    """Add a channel, and its command ``name``: `gossip hi` talks on it, and
    `gossip` alone turns it on or off.

        OFF = api.flag(api.CommFlag, "nonewbie", 1 << 28)
        api.channel("newbie", off=OFF, to_others="[[NEWBIE]] $n: $t")

    ``off`` is the comm flag of one who has it off. ``title``, ``to_self``,
    ``to_others`` and ``listed`` are stock's words when left out: "Newbie
    channel is now ON.", "You newbie '$t'", "$n newbies '$t'", and the name in
    the list of `channels` (listed="": not there). ``heard_at`` is the least
    position in which one hears it. ``scope(ch, listener)`` says who may hear
    it (None: everyone; api.same_area). The rest is as in `command`:
    ``override`` takes the place of another pack's channel, or of a command
    that was none (stock's shout). `drop_command`
    takes one away."""
    row = channels.Channel(
        name=name,
        off=off,
        title=name.capitalize() if title is None else title,
        to_self="You %s '$t'" % name if to_self is None else to_self,
        to_others="$n %ss '$t'" % name if to_others is None else to_others,
        heard_at=heard_at,
        scope=scope,
        listed=name if listed is None else listed,
    )
    # override: the command's own check is enough; its old holder may be no channel (stock's shout).
    channels.CHANNELS.add(name, row, None if override else False)

    def talk(ctx: CommandCtx) -> None:
        channels.play(ctx.ch, ctx.arg, row)

    talk.__name__ = "do_" + name
    command(name, pos=pos, level=level, log=log, show=show, aliases=aliases, override=override, before=before)(talk)
    return row


def _dropped(ctx: CommandCtx) -> None:
    """Nobody's trust reaches a dropped command (drop_command)."""


def drop_command(name: str) -> None:
    """Take another pack's command, or channel, away: nobody can type it, and a
    prefix finds the next one. An alias is a command too ("." of gossip)."""
    register(name, _dropped, pos=merc.POS_DEAD, level=merc.MAX_LEVEL + 1, show=0, override=True)


def spell(
    name: str,
    *,
    skill_level: dict[str, int],  # each guild's name to its level
    rating: dict[str, int],  # each guild's name to its rating
    target: int,
    min_pos: int,
    slot: int,
    min_mana: int,
    beats: int,
    noun_damage: str = "",
    msg_off: str = "",
    msg_obj: str = "",
    pgsn: None = None,  # stock's gsn pointer; the port keeps none
    override: bool = False,  # take the place of another pack's spell of that name
) -> Callable[[_SpellF], _SpellF]:
    """Register a ctx-style spell. The wrapped func takes a single ctx."""

    def deco(func: _SpellF) -> _SpellF:
        def shim(sn: str, lvl: int, ch: Living, vo: Living | Items | None, tgt: int) -> None:
            if handler_magic.cast_refused(ch, vo):
                return None
            if hooks.spell_stopped(ch, sn, vo):
                return None
            return func(SpellCtx(sn, lvl, ch, vo, tgt))

        shim.__name__ = func.__name__
        const.SPELLS.add(
            name,
            const.skill_type(
                name=name,
                skill_level=skill_level,
                rating=rating,
                spell_fun=shim,
                target=target,
                minimum_position=min_pos,
                pgsn=pgsn,
                slot=slot,
                min_mana=min_mana,
                beats=beats,
                noun_damage=noun_damage,
                msg_off=msg_off,
                msg_obj=msg_obj,
            ),
            override,
        )
        return func

    return deco


def special(name: str, *, override: bool = False) -> Callable[[_SpecialF], _SpecialF]:
    """Register a special procedure under the name an area's mobiles.json uses."""

    def deco(func: _SpecialF) -> _SpecialF:
        _special.SPECIALS.add(name, func, override)
        return func

    return deco


def _row_class[R: Row](
    kind: Kind[str, type[R]], name: str, base: type[R], override: bool
) -> Callable[[type[R]], type[R]]:
    def deco(cls: type[R]) -> type[R]:
        if not (isinstance(cls, type) and issubclass(cls, base)):
            raise TypeError("a %s needs a subclass of api.%s, not %r" % (kind.name, base.__name__, cls))
        kind.add(name, cls, override)
        return cls

    return deco


def race(name: str, *, override: bool = False) -> Callable[[type[Race]], type[Race]]:
    """Give the race of that name in race_table.json a class of its own: its
    behavior, and fields its row must then have. A race that players may pick
    takes a subclass of api.PcRace."""
    return _row_class(const.RACES, name, Race, override)


def guild(name: str, *, override: bool = False) -> Callable[[type[Guild]], type[Guild]]:
    """Give the class of that name in guild_table.json a class of its own."""
    return _row_class(const.GUILDS, name, Guild, override)
