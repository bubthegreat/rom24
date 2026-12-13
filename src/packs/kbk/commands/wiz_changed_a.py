"""KBK's own versions of stock's immortal commands (act_wiz.c), part one:
sockets, outfit, advance, afk, deny, flag, reboo, reboot, set, shutdown,
force and load. Each takes the place of core's (override=True); its
docstring says what KBK changes.

goto, trust and pecho stay core's: KBK's C is stock's there (pecho only adds
KBK's colour conversion, which the engine does when it sends).
"""

from __future__ import annotations

import os
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    comm,
    const,
    fight,
    flags,
    game_utils,
    handler_ch,
    handler_game,
    handler_pc,
    instance,
    merc,
    nanny,
    object_creator,
    settings,
    state_checks,
    update,
)
from rom24.flags import AffectFlag, CommFlag, PlrFlag, WeaponFlag, WizFlag

if TYPE_CHECKING:
    import enum
    import types
    from collections.abc import Callable

    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _run(ch: Living, name: str, argument: str) -> None:
    """KBK ``do_<name>(ch, argument)``: the command of that name as the game
    has it now (KBK's where ported)."""
    api.pack_module("kbk/lib/progs_helpers.py").command(ch, name, argument)


GOD_LOG = "glog.txt"  # KBK merc.h 3467 GOD_LOG_FILE, in the system folder


def log_naughty(ch: Living, argument: str, logtype: int) -> None:
    """KBK act_wiz.c log_naughty 6213-6227: a line in the gods' log of what
    an immortal loads (1), sets (2) or strings (3)."""
    line = {1: "LOAD: %s is loading %s.\n", 2: "SET: %s is setting %s.\n", 3: "STRING: %s is stringing %s.\n"}
    if logtype not in line:
        return
    with open(os.path.join(settings.SYSTEM_DIR, GOD_LOG), "a", encoding="utf-8") as fp:
        fp.write(line[logtype] % (ch.name, argument))


# --- sockets ---------------------------------------------------------------------------------

# KBK act_wiz.c 5327-5342: what each state of a connection is called. KBK's
# states that the engine has not (rolling stats, ethos, cabal) never come.
_STATES = (
    (nanny.con_playing, "Playing"),
    (nanny.con_get_name, "Getting name"),
    (nanny.con_get_old_password, "Getting password"),
    (nanny.con_confirm_new_name, "Confirming name"),
    (nanny.con_get_new_password, "Getting new pwd"),
    (nanny.con_confirm_new_password, "Confirm new pwd"),
    (nanny.con_get_new_race, "Getting race"),
    (nanny.con_get_new_sex, "Getting sex"),
    (nanny.con_get_new_class, "Getting class"),
    (nanny.con_default_choice, "Get hometown"),
    (nanny.con_get_alignment, "Getting alignment"),
    (nanny.con_read_imotd, "Getting Imotd"),
    (nanny.con_read_motd, "Getting motd"),
)


def _state_name(d: TelnetClient) -> str:
    return next((name for state, name in _STATES if d.is_connected(state)), "null")


@api.command("sockets", pos=merc.POS_DEAD, level=59, override=True)
def do_sockets(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_sockets 5308-5364 (interp.c 117: level 59, stock's
    L4): each connection's state by name, minutes on, race and class, and,
    to a level 60 only, its address. Stock shows the state's number.

    The engine reads a returning player's file only after the password:
    until then its minutes are 0 and it is seen by its name."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    count = 0
    lines = []
    for d in merc.descriptor_list:
        who = d.character
        seen = who.pfile_view() if isinstance(who, nanny.CharDummy) else who
        if who is None or (seen is not None and not ch.can_see(seen)):
            continue
        if arg and not game_utils.is_name(arg, who.name) and not (d.original and game_utils.is_name(arg, d.original.name)):
            continue
        count += 1
        playing = d.is_connected(nanny.con_playing)
        living = cast("Living", who)  # Living: one who plays has its file read
        shown = d.original or who
        name = shown.name if isinstance(shown, nanny.CharDummy) else _state().original_name(shown)
        logon = getattr(who, "logon", merc.current_time)
        lines.append(
            "[%3d %18s %4d %5s %s] %-15s %s@%s\n"
            % (
                d.fileno,
                _state_name(d),
                int((merc.current_time - logon) // 60),
                const.pc_race_table[living.race.name].who_name if playing else "     ",
                cast("const.Guild", living.guild).who_name if playing else "   ",
                d.address if ch.level == 60 else "unknown",
                name,
                getattr(d, "host", d.address) if ch.level == 60 else "unknown",
            )
        )
    if count == 0:
        ch.send("No one by that name is connected.\n")
        return
    lines.append("Total of %d user%s online.\n" % (count, "" if count == 1 else "s"))
    comm.page_to_char("".join(lines), ch)


# --- outfit ----------------------------------------------------------------------------------

# KBK act_wiz.c 928-1028: each empty slot and the newbie thing for it.
_OUTFIT = (
    ("body", 1210), ("left_finger", 1214), ("right_finger", 1214), ("neck", 1213), ("collar", 1213),
    ("legs", 1217), ("feet", 1218), ("hands", 1212), ("arms", 1211), ("about", 1221), ("waist", 1216),
    ("left_wrist", 1215), ("right_wrist", 1215),
)
NEWBIE_SHIELD, NEWBIE_MAP, NEWBIE_GUIDE = 1220, 1222, 1205


def _newbie_thing(ch: Living, vnum: int, wear: bool) -> None:
    item = object_creator.create_item(instance.item_templates[vnum], 0)
    if wear:
        item.cost = 0
    ch.put(item)
    if wear:
        ch.wear_obj(item, False)


@api.command("outfit", pos=merc.POS_RESTING, override=True)
def do_outfit(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_outfit 916-1057: any level may ask; every empty slot
    gets KBK's newbie armor (worn as `wear` does), a map and a guide too, and
    the "outfit" affect keeps one from asking again for 80 hours. Stock
    gives the school's things to level 5 and under.

    KBK's wear_obj (act_obj.c 1630) has no level gate; the engine's
    wear_obj, which the pack's `wear` uses too, has stock's. So one under
    the newbie armor's level (45) is told so and carries it."""
    ch = ctx.ch
    if ch.is_affected("outfit"):
        ch.send("You cannot yet reequip yourself.\n")
        return
    for slot, vnum in _OUTFIT:
        if ch.get_eq(slot) is None:
            _newbie_thing(ch, vnum, True)
    wield = ch.get_eq("main_hand")
    if (wield is None or not wield.weapon_flags & WeaponFlag.TWO_HANDED) and ch.get_eq("light") is None and ch.get_eq("off_hand") is None:
        _newbie_thing(ch, NEWBIE_SHIELD, True)
    _newbie_thing(ch, NEWBIE_MAP, False)
    _newbie_thing(ch, NEWBIE_GUIDE, False)
    ch.send("You have been equipped by the gods.\n")
    ch.send("You may buy weapons and instruments one south and one up from the recall pit in Midgaard.\n")
    helpers = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch.affect_add(
        helpers.affect(
            "outfit", ch.level, 80, bitvector=AffectFlag.INFRARED, aftype=_state().AFT_SKILL, msg="grants newbie gear"
        )
    )


# --- advance ---------------------------------------------------------------------------------


def _exp_per_level(victim: Pc) -> int:
    """KBK skills.c exp_per_level 411-421, at the victim's level now."""
    guild = victim.guild.name if victim.guild else ""
    return cast("int", api.pack_module("kbk/hooks/experience.py").per_level(victim.race.name, guild, victim.level))


@api.command("advance", pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, override=True)
def do_advance(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_advance 3717-3802. Not stock's: its own words; one
    brought down starts again with 10 health, 100 mana and moves for good
    (perm_*), no practices nor trains, and a total of 1 experience; trust
    stays. Experience is KBK's exp_per_level(victim) times the level: the
    first point of the next level."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1 or not arg2 or not game_utils.is_number(arg2):
        ch.send("Syntax: advance <char> <level>.\n")
        return
    found = ch.get_char_world(arg1)
    if found is None:
        ch.send("That player is not here.\n")
        return
    if found.is_npc():
        ch.send("Not on NPC's.\n")
        return
    victim = cast("Pc", found)  # Pc: is_npc() above
    level = game_utils.atoi(arg2)
    if level < 1 or level > 60:
        ch.send("Level must be 1 to 60.\n")
        return
    if level > ch.trust:
        ch.send("Limited to your trust level.\n")
        return
    if level <= victim.level:
        ch.send("You lower their level!\n")
        victim.send("**** OOOOHHHHHHHHHH  NNNNOOOO ****\n")
        victim.level = 1
        _state().char(victim).exp_total = 1
        victim.exp = _exp_per_level(victim)
        victim.max_hit = victim.perm_hit = 10
        victim.max_mana = victim.perm_mana = 100
        victim.max_move = victim.perm_move = 100
        victim.practice = victim.train = 0
        victim.hit, victim.mana, victim.move = victim.max_hit, victim.max_mana, victim.max_move
        update.advance_level(victim, True)
    else:
        ch.send("You raise their level!\n")
        victim.send("**** OOOOHHHHHHHHHH  YYYYEEEESSS ****\n")
    for _level in range(victim.level, level):
        victim.level += 1
        update.advance_level(victim, True)
    victim.send("You are now level %d.\n" % victim.level)
    victim.exp = _exp_per_level(victim) * max(1, victim.level)
    victim.save(force=True)


# --- afk -------------------------------------------------------------------------------------


@api.command("afk", pos=merc.POS_DEAD, level=52, override=True)
def do_afk(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_afk 6608-6625 (interp.c 439: immortals of level 52,
    any position; stock: everyone, asleep or more): its own words, a line
    on wiznet's links, and the tells waiting are shown when it ends."""
    ch = ctx.ch
    if ch.comm & CommFlag.AFK:
        ch.comm &= ~CommFlag.AFK
        ch.send("AFK removed.\n")
        handler_game.wiznet("$N is no longer AFK.", ch, None, WizFlag.LINKS, 0, 0)
        _run(ch, "replay", "")
        return
    ch.comm |= CommFlag.AFK
    ch.send("AFK set.\n")
    handler_game.wiznet("$N is now AFK.", ch, None, WizFlag.LINKS, 0, 0)


# --- deny ------------------------------------------------------------------------------------


@api.command("deny", pos=merc.POS_DEAD, level=58, log=merc.LOG_ALWAYS, override=True)
def do_deny(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_deny 1249-1294 (interp.c 450: level 58, stock's L1).
    Not stock's: the denial goes on the player's history, and after the quit
    the player's file goes among the dead (KBK's delete_char with the file
    kept, sqlite.c 778-820: dead_char/; here PLAYER_DIR/dead, as a death for
    good keeps it), so the name cannot be used again until `undeny`. KBK's
    rows of the name in its database (bounties, charmed mobs, pk logs) are
    not kept here."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Deny whom?\n")
        return
    victim = ch.get_char_world(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("Not on NPC's.\n")
        return
    if victim.trust >= ch.trust:
        ch.send("You failed.\n")
        return
    victim.act |= PlrFlag.DENY
    victim.send("You are denied access!\n")
    handler_game.wiznet("$N denies access to %s" % victim.name, ch, None, WizFlag.PENALTIES, WizFlag.SECURE, 0)
    ch.send("OK.\n")
    cast("Pc", victim).save(force=True)  # Pc: is_npc() above
    fight.stop_fighting(victim, True)
    state = _state()
    state.char(victim).pause = 0
    api.pack_module("kbk/lib/wiz_helpers.py").add_history(None, victim, "AUTO: Denied by %s.\n" % state.original_name(ch))
    name = state.original_name(victim)
    victim.do_quit("")
    handler_pc.retire_pfile(name, dead=True)


# --- flag ------------------------------------------------------------------------------------

_SYNTAX_HEAD = (
    "Syntax:\n",
    "  flag mob  <name> <field> <+/-/=> <flags>\n",
    "  flag char <name> <field> <+/-/=> <flags>\n",
)
_SYNTAX_TAIL = (
    "  mob  flags: act,aff,off,imm,res,vuln,form,part\n",
    "  char flags: plr,comm,aff,imm,res,vuln\n",
    "  obj flags:  wear,extra,weaponflags,restricts\n",
    "  +: add flag, -: remove flag, = set equal to\n",
    "  otherwise flag toggles the flags listed.\n",
)
# KBK act_wiz.c 7314-7400: the fields of a character, in KBK's order (it has
# no "aff", whatever its syntax says), with the kind of character each needs
# (True: a mob, False: a player, None: either) and the words when it is not.
_CHAR_FIELDS: tuple[tuple[str, str, type[enum.IntFlag], bool | None, str], ...] = (
    ("act", "act", flags.ActFlag, True, "Use plr for PCs.\n"),
    ("plr", "act", flags.PlrFlag, False, "Use act for NPCs.\n"),
    ("immunity", "imm_flags", flags.ImmFlag, None, ""),
    ("resist", "res_flags", flags.ImmFlag, None, ""),
    ("vuln", "vuln_flags", flags.ImmFlag, None, ""),
    ("off", "off_flags", flags.OffFlag, True, "OFF can't be set on PCs.\n"),
    ("form", "form", flags.FormFlag, True, "Form can't be set on PCs.\n"),
    ("parts", "parts", flags.PartFlag, True, "Parts can't be set on PCs.\n"),
    ("comm", "comm", flags.CommFlag, False, "Comm can't be set on NPCs.\n"),
)
# KBK tables.c restrict_flags 576-607, in its order: each name and the word
# the area converter keeps in an object's `restrict` list (all settable).
_RESTRICTS = (
    ("human_only", "human"), ("dwarf_only", "dwarf"), ("elf_only", "elf"), ("drow_only", "drow"),
    ("giant_only", "giant"), ("centuar_only", "centaur"), ("troll_only", "troll"), ("draconian_only", "draconian"),
    ("gnome_only", "gnome"), ("warrior_only", "warrior"), ("thief_only", "thief"), ("zealot_only", "zealot"),
    ("AP_only", "anti_paladin"), ("bard_only", "bard"), ("ranger_only", "ranger"), ("channeler_only", "channeler"),
    ("assassin_only", "assassin"), ("necromancer_only", "necromancer"), ("elementalist_only", "elementalist"),
    ("healer_only", "healer"), ("rager_only", "rager"), ("ancient_only", "ancient"), ("sylvan_only", "sylvan"),
    ("mage_only", "mage"), ("arcana_only", "arcana"), ("knight_only", "knight"), ("outlaw_only", "outlaw"),
    ("bounty_only", "bounty"), ("newbie_only", "newbie"), ("paladin_only", "paladin"),
)


class _Field:
    """One field that `flag` changes: its table (each name, bit and whether
    it may be set), its bits now, how they are written, and the bit that
    never changes (the npc bit of act; 0: none)."""

    def __init__(self, table: list[tuple[str, int, bool]], read: int, write: Callable[[int], None], fixed: int = 0) -> None:
        self.table = table
        self.read = read
        self.write = write
        self.fixed = fixed


def _table(family: type[enum.IntFlag]) -> list[tuple[str, int, bool]]:
    return [(name, int(value), flags.is_settable(value)) for name, value in flags.names(family).items()]


def _char_field(ch: Living, victim: Living, arg3: str) -> _Field | None:
    for name, attr, family, npc, wrong in _CHAR_FIELDS:
        if not name.startswith(arg3):
            continue
        if npc is not None and victim.is_npc() != npc:
            ch.send(wrong)
            return None

        def write(bits: int, attr: str = attr, family: type[enum.IntFlag] = family) -> None:
            setattr(victim, attr, family(bits))

        fixed = int(flags.ActFlag.NPC) if attr == "act" else 0
        return _Field(_table(family), int(getattr(victim, attr)), write, fixed)
    ch.send("That's not an acceptable flag.\n")
    return None


def _obj_field(ch: Living, obj: Items, arg3: str) -> _Field | None:
    if "wear".startswith(arg3):

        def wear(bits: int) -> None:
            obj.wear_flags = flags.WearFlag(bits)

        return _Field(_table(flags.WearFlag), int(obj.wear_flags), wear)
    if "weaponflags".startswith(arg3):
        if obj.item_type != merc.ITEM_WEAPON:
            ch.send("That is not a weapon.\n")
            return None

        def weapon(bits: int) -> None:
            obj.weapon_flags = WeaponFlag(bits)

        return _Field(_table(WeaponFlag), int(obj.weapon_flags), weapon)
    if "restricts".startswith(arg3):
        held = cast("list[str]", obj.packs["kbk"].restrict)
        table = [(name, 1 << pos, True) for pos, (name, _word) in enumerate(_RESTRICTS)]
        old = sum(1 << pos for pos, (_name, word) in enumerate(_RESTRICTS) if word in held)

        def restricts(bits: int) -> None:
            obj.packs["kbk"].restrict = [word for pos, (_name, word) in enumerate(_RESTRICTS) if bits & 1 << pos]

        return _Field(table, old, restricts)
    ch.send("That's not an acceptable flag.\n")
    return None


@api.command("flag", pos=merc.POS_DEAD, level=60, log=merc.LOG_ALWAYS, override=True)
def do_flag(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_flag 7255-7520 (interp.c 454: level 60, stock's L4).
    Not stock's (flags.c):

    - It reads a fourth word and drops it; the operator is the first letter
      of the word after it. So `flag char Bob plr + holylight` toggles.
    - A mob's off flags may be set; "aff" is no field (any more).
    - `flag obj <name> wear|weaponflags|restricts`: an object's wear flags,
      weapon flags, or the races, classes and cabals that may use it.
    - Only an implementor (60) changes a flag that may not be set; with "="
      such a flag that is on goes off. A line for each flag changed.

    As in core, a mob's or player's npc bit never changes (Living.is_npc)."""
    ch = ctx.ch
    arg1, arg2, arg3, _arg4 = ctx.word(), ctx.word(), ctx.word(), ctx.word()
    argument = ctx.arg.lstrip()
    op = argument[:1]
    if op in ("=", "-", "+"):
        argument, _word = game_utils.read_word(argument)
    if not arg1:
        for line in _SYNTAX_HEAD + ("  flag obj  <name> <field> <+/-/=> <flags>\n",) + _SYNTAX_TAIL:
            ch.send(line)
        return
    if not arg2:
        ch.send("What do you wish to set flags on?\n")
        return
    if not arg3:
        ch.send("You need to specify a flag to set.\n")
        return
    if not argument:
        ch.send("Which flags do you wish to change?\n")
        return
    prefix = api.pack_module("kbk/lib/extra_helpers.py").prefix
    if prefix(arg1, "mob") or prefix(arg1, "char"):
        victim = ch.get_char_world(arg2)
        if victim is None:
            ch.send("You can't find them.\n")
            return
        victim.zone = None
        field = _char_field(ch, victim, arg3)
    elif prefix(arg1, "obj"):
        obj = ch.get_item_world(arg2)
        if obj is None:
            ch.send("That item does not exist.\n")
            return
        field = _obj_field(ch, obj, arg3)
    else:
        for line in _SYNTAX_HEAD + _SYNTAX_TAIL:
            ch.send(line)
        return
    if field is None:
        return
    old = field.read
    new = old if op != "=" else 0
    marked = 0
    while argument:
        argument, word = game_utils.read_word(argument)
        if not word:
            break
        bit = next((bit for name, bit, _settable in field.table if name.lower().startswith(word.lower())), 0)
        if not bit:
            ch.send("That flag doesn't exist!\n")
            return
        marked |= bit
    for _name, bit, settable in field.table:
        if not (ch.trust == merc.MAX_LEVEL or settable) or not marked & bit:
            continue
        if bit == field.fixed:
            continue
        if op in ("=", "+"):
            new |= bit
            ch.send("You set that flag.\n")
        elif op == "-":
            new &= ~bit
            ch.send("You removed that flag.\n")
        elif new & bit:
            new &= ~bit
            ch.send("You removed that flag.\n")
        else:
            new |= bit
            ch.send("You set that flag.\n")
    if field.fixed:
        new = (new & ~field.fixed) | (old & field.fixed)
    field.write(new)


# --- reboot, shutdown ------------------------------------------------------------------------


@api.command("reboo", pos=merc.POS_DEAD, level=merc.L3, show=0, override=True)
def do_reboo(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_reboo 3093-3098 (interp.c 460: L3, stock's L1): a
    second line."""
    ctx.ch.send("If you want to REBOOT, spell it out.\n")
    ctx.ch.send("Use: 'reboot nosave',if you don't want players saved at reboot.\n")


def _close_all(strip: tuple[str, ...]) -> None:
    """KBK act_wiz.c 3121-3139 and 3163-3172: each player who plays (KBK's
    connected 0) loses ``strip`` and is saved, and every connection closes.
    One still making a character is not saved."""
    for d in merc.descriptor_list[:]:
        vch = handler_ch.CH(d)
        if isinstance(vch, handler_pc.Pc) and d.is_connected(nanny.con_playing):
            for name in strip:
                if state_checks.is_affected(vch, name):
                    vch.affect_strip(name)
            vch.save(logout=True, force=True)
        comm.close_socket(d)


@api.command("reboot", pos=merc.POS_DEAD, level=60, log=merc.LOG_ALWAYS, override=True)
def do_reboot(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_reboot 3100-3144 (interp.c 461: level 60, stock's
    L1). Not stock's: "Rebooting now!" for everyone, whoever reboots and
    however invisible; then all are restored, everyone saves (`force all
    save`, `save`), and channel and defiance end before the last save.

    KBK means "reboot nosave" to say nothing, but its C reads the word
    wrongly (one_argument(arg, argument): its arguments are swapped), so it
    always speaks; so does this. KBK's do_asave("world") saves the areas
    that OLC changed: the engine has no OLC, and its area files are not
    written by the game (src/packs/kbk/areas)."""
    ch = ctx.ch
    ch.do_echo("Rebooting now!")
    comm.done = True
    comm.shutdown_reason = "reboot by %s" % ch.name
    _run(ch, "restore", "all")
    _run(ch, "force", "all save")
    _run(ch, "save", "")
    _close_all(("channel", "defiance"))


@api.command("shutdown", pos=merc.POS_DEAD, level=60, log=merc.LOG_ALWAYS, override=True)
def do_shutdown(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_shutdown 3152-3180 (interp.c 465: level 60, stock's
    L1): "Shutting down now!", not who did it, in the shutdown file and to
    everyone (unless the immortal is invisible at hero or more); one still
    making a character is not saved."""
    ch = ctx.ch
    buf = "Shutting down now!"
    game_utils.append_file(ch, settings.SHUTDOWN_FILE, buf)
    if ch.invis_level < merc.LEVEL_HERO:
        ch.do_echo(buf + "\n")
    comm.done = True
    comm.shutdown_reason = "shutdown by %s" % ch.name
    _close_all(())


# --- set, force, load ------------------------------------------------------------------------


@api.command("set", pos=merc.POS_DEAD, level=60, log=merc.LOG_ALWAYS, override=True)
def do_set(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_set 4277-4319 (interp.c 463: level 60, stock's L2):
    the gods' log gets each use (log_naughty), and the syntax says
    "mob/char". The fields are the set commands' (mset, sset, oset, rset)."""
    ch = ctx.ch
    log_naughty(ch, ctx.arg, 2)
    arg = ctx.word()
    argument = ctx.arg.lstrip()
    if not arg:
        ch.send("Syntax:\n")
        ch.send("  set mob/char   <name> <field> <value>\n")
        ch.send("  set obj   <name> <field> <value>\n")
        ch.send("  set room  <room> <field> <value>\n")
        ch.send("  set skill <name> <spell or skill> <value>\n")
        return
    if "mobile".startswith(arg) or "character".startswith(arg):
        ch.do_mset(argument)
    elif "skill".startswith(arg) or "spell".startswith(arg):
        ch.do_sset(argument)
    elif "object".startswith(arg):
        ch.do_oset(argument)
    elif "room".startswith(arg):
        # Stock and KBK have no "rset" word: only set reaches it (core's).
        api.pack_module("core/commands/do_set.py").do_rset(api.CommandCtx(ch, argument))
    else:
        do_set(api.CommandCtx(ch, ""))


@api.command("force", pos=merc.POS_DEAD, level=56, log=merc.LOG_ALWAYS, override=True)
def do_force(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_force 5477-5607 (interp.c 469: level 56, stock's L7):
    stock's, but no one may be forced to use a mob's command (a first word
    that starts "mob") as well as delete."""
    _rest, arg = game_utils.read_word(ctx.arg)
    if arg and _rest:
        _more, arg2 = game_utils.read_word(_rest)
        if arg2.lower() == "delete" or "mob".startswith(arg2.lower()):
            ctx.ch.send("That will NOT be done.\n")
            return
    api.pack_module("core/commands/do_force.py").do_force(ctx)


@api.command("load", pos=merc.POS_DEAD, level=58, log=merc.LOG_ALWAYS, override=True)
def do_load(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_load 3533-3560 (interp.c 470: level 58, stock's L4):
    stock's, and the gods' log gets each use (log_naughty)."""
    ch = ctx.ch
    log_naughty(ch, ctx.arg, 1)
    arg = ctx.word()
    argument = ctx.arg.lstrip()
    if not arg:
        ch.send("Syntax:\n")
        ch.send("  load mob <vnum>\n")
        ch.send("  load obj <vnum> <level>\n")
        return
    if arg in ("mob", "char"):
        ch.do_mload(argument)
        return
    if arg == "obj":
        ch.do_oload(argument)
        return
    do_load(api.CommandCtx(ch, ""))
