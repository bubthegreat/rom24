"""Wave 3, Task 13: stock act_wiz.c audit, Part 2.

Part 2 covers every command from do_newlock to the end of act_wiz.c by
stock function name, and the helpers obj_check and recursive_clone. One
test (or one parametrized case) per divergence found. Each test states the
stock behavior with its file and line, and drives the real command through
run() where it can.

Raw output keeps the port's colour escapes: "[[" prints as "[".
"""
import os
import types

import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import (
    comm,
    const,
    db,
    handler_game,
    handler_pc,
    instance,
    merc,
    settings,
)
from rom24.flags import CommFlag, ExtraFlag, RoomFlag, WeaponFlag, WearFlag, WizFlag

ROOM = 3008  # The Defunct Reception: a notice and a letter, no mobs
TEMPLE = 3001  # The Temple Of Mota: a plaque, three exits
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD  # "sword sub merc", value ['sword', 1, 6, 3, 0]
BAG = 3032  # "bag", a container
POTION = 105  # value [6, 'armor', 'cure blindness', '', '']
DRINK = 303  # value [2, 2, 'blood', 0, 0]


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.extract(True)


def _sn(name):
    """Stock sn: the skill's index in skill_table (const.c order)."""
    return list(const.skill_table).index(name)


class _PlayingDesc:
    """A CON_PLAYING descriptor stand-in whose output reaches `character`."""

    def __init__(self, character):
        self.character = character
        self.original = None
        self.snoop_by = None

    def is_connected(self, state):
        return True

    def send(self, text):
        self.character.captured.append(text)


# --- do_smote (act_wiz.c 343-434) ------------------------------------------


def test_smote_turns_the_listener_name_into_you(discord, booted_world):
    """act_wiz.c do_smote 371-431: each listener with a descriptor whose
    name is in the text gets it with that name as "you" ("Name's" as
    "your"); a listener whose name is not in it gets it as typed. The port
    called game_utils.mass_replace with one argument: TypeError for any
    listener named in the text."""
    actor = make_pc(name="Smoteamy", level=merc.MAX_LEVEL, room_vnum=ROOM)
    bob = make_pc(name="Smotebob", level=5, room_vnum=ROOM)
    other = make_pc(name="Smoteother", level=5, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        text = "Smoteamy pokes Smotebob's nose and waves at Smotebob."
        assert run(actor, "smote " + text) == text + "\n"
        assert bob.captured[-1] == "Smoteamy pokes your nose and waves at you.\n"
        assert other.captured[-1] == text + "\n"
        assert discord.drain() == []
    finally:
        _gone(actor, bob, other, mob)


def test_smote_resets_the_match_count_for_each_listener(discord, booted_world):
    """act_wiz.c do_smote 348 sets `matches` to 0 once, before the listener
    loop, and only the letter loop resets it: in stock, when the text ends
    with one listener's name, the next listener's pass starts with that
    count, so a name of another length is not matched.

    Owner ruling 2026-10-12 (wave-4 backlog item 15): stock plainly meant
    each listener's pass to start fresh, so the port resets `matches` at
    the top of the per-listener loop. This inverts the old pin of stock's
    carried-over count (do_smote.py cites this item)."""
    actor = make_pc(name="Smoteamy", level=merc.MAX_LEVEL, room_vnum=ROOM)
    cy = make_pc(name="Smotecy", level=5, room_vnum=ROOM)
    bob = make_pc(name="Smotebob", level=5, room_vnum=ROOM)  # newest: first
    try:
        run(actor, "smote Smoteamy hugs Smotecy and Smotebob")
        assert bob.captured[-1] == "Smoteamy hugs Smotecy and you\n"
        assert cy.captured[-1] == "Smoteamy hugs you and Smotebob\n"
        assert discord.drain() == []
    finally:
        _gone(actor, cy, bob)


# --- do_shutdown (act_wiz.c 2037-2062) --------------------------------------


def test_shutdown_appends_to_the_shutdown_file(discord, booted_world, monkeypatch, tmp_path):
    """act_wiz.c do_shutdown 2044-2051: "Shutdown by %s." goes to
    append_file(ch, SHUTDOWN_FILE, buf) (merc.h 2057, "shutdown.txt"), then
    "\\n\\r" is added and the result is echoed: do_echo adds its own
    newline, so a blank line follows. The port wrote no file and echoed one
    line."""
    closed = []
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    monkeypatch.setattr(comm, "close_socket", lambda d: closed.append(d))
    shutdown_file = tmp_path / "shutdown.txt"
    monkeypatch.setattr(settings, "SHUTDOWN_FILE", str(shutdown_file))
    imm = make_pc(name="Shutimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    desc = _PlayingDesc(imm)
    monkeypatch.setattr(merc, "descriptor_list", [desc])
    try:
        assert run(imm, "shutdown") == "global> Shutdown by Shutimm.\n\n"
        assert shutdown_file.read_text() == "[ 3008] Shutimm: Shutdown by Shutimm.\n"
        assert closed == [desc]
        assert comm.done is True
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_switch (act_wiz.c 2178-2245) ----------------------------------------


def test_switch_copies_the_comm_flags(discord, booted_world):
    """act_wiz.c do_switch 2241: `victim->comm = ch->comm` copies the bits.
    The port shared one Bit object, so a channel the switched body turned
    off in place ("deaf") turned off for the player too."""
    imm = make_pc(name="Switchimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.name = "switchbody"
    try:
        assert run(imm, "switch switchbody") == "Ok.\n"
        assert not imm.comm & CommFlag.DEAF
        mob.interpret("deaf")
        assert mob.comm & CommFlag.DEAF
        assert not imm.comm & CommFlag.DEAF
        mob.interpret("return")
        assert imm.desc is not None
        assert discord.drain() == []
    finally:
        if mob.desc is not None:
            mob.interpret("return")
        _gone(imm, mob)


# --- do_oload (act_wiz.c 2493-2541) -----------------------------------------


@pytest.mark.parametrize(
    "line, expected, loads",
    [
        ("oload +%d" % SWORD, "Ok.\n", True),
        ("oload -1", "No object has that vnum.\n", False),
        ("oload %d -1" % SWORD, "Level must be be between 0 and your level.\n", False),
        ("oload %d +5" % SWORD, "Ok.\n", True),
    ],
)
def test_oload_reads_signed_numbers(discord, booted_world, line, expected, loads):
    """act_wiz.c do_oload 2503-2526: is_number allows a sign, and atoi
    reads it. "+3702" is vnum 3702, "-1" is no vnum, and a level of -1 is
    out of range. The port used isdigit() and gave the syntax line."""
    imm = make_pc(name="Oloadimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        before = set(imm.inventory)
        assert run(imm, line) == expected
        made = [instance.items[i].vnum for i in set(imm.inventory) - before]
        assert made == ([SWORD] if loads else [])
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_trust (act_wiz.c 2714-2752) -----------------------------------------


def test_trust_reads_a_signed_level(discord, booted_world):
    """act_wiz.c do_trust 2725-2741: is_number allows a sign, so "-1"
    reaches "Level must be 0 (reset) or 1 to 60." and "+5" is 5. The port
    used isdigit() and gave the syntax line for both."""
    imm = make_pc(name="Trustimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    victim = make_pc(name="Trustvictim", level=5, room_vnum=ROOM)
    try:
        assert run(imm, "trust trustvictim -1") == "Level must be 0 (reset) or 1 to 60.\n"
        assert run(imm, "trust trustvictim +7") == ""
        assert victim.trust == 7
        assert discord.drain() == []
    finally:
        _gone(imm, victim)


# --- do_restore (act_wiz.c 2756-2840) ---------------------------------------


def test_restore_sends_the_wiznet_line(discord, booted_world, monkeypatch):
    """act_wiz.c do_restore 2835-2837: wiznet("$N restored %s") with the
    victim's name. The port passed a (format, name) tuple to wiznet, so a
    listener with WIZ_RESTORE on crashed the command."""
    imm = make_pc(name="Restoreimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    victim = make_pc(name="Restorevictim", level=5, room_vnum=ROOM)
    listener = make_pc(name="Restorewatch", level=merc.MAX_LEVEL, room_vnum=ROOM)
    listener.wiznet |= WizFlag.ON
    listener.wiznet |= WizFlag.RESTORE
    monkeypatch.setattr(merc, "descriptor_list", [_PlayingDesc(listener)])
    try:
        victim.hit = 1
        assert run(imm, "restore restorevictim") == "Ok.\n"
        assert victim.hit == victim.max_hit
        assert listener.captured[-1] == "Restoreimm restored Restorevictim\n"
        assert discord.drain() == []
    finally:
        _gone(imm, victim, listener)


# --- do_slookup (act_wiz.c 3162-3200) ---------------------------------------


def test_slookup_prints_the_sn_number(discord, booted_world):
    """act_wiz.c do_slookup 3175-3197: "Sn: %3d  Slot: %3d  Skill/spell:
    '%s'" with the skill's number. The port printed the name in a 15-wide
    field."""
    imm = make_pc(name="Slookupimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        assert run(imm, "slookup armor") == (
            "Sn:   2  Slot:   1  Skill/spell: 'armor'\n"
        )
        out = run(imm, "slookup all")
        assert out.startswith("Sn:   0  Slot:   0  Skill/spell: 'reserved'\n")
        assert "Sn:   2  Slot:   1  Skill/spell: 'armor'\n" in out
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_set / do_rset (act_wiz.c 3204-3245, 3976-4041) ---------------------


def test_set_room_runs_stock_rset(discord, booted_world):
    """act_wiz.c do_set 3238-3242 runs do_rset for "room"; do_rset
    (3976-4041) was missing, so "set room ..." raised AttributeError.
    do_rset: the syntax lines; find_location and "No such location.";
    is_number and "Value must be numeric."; flags and sector by
    str_prefix, set with no message; anything else gives the syntax."""
    imm = make_pc(name="Rsetimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    room = _room(ROOM)
    flags, sector = room.room_flags, room.sector_type
    syntax = (
        "Syntax:\n"
        "  set room <location> <field> <value>\n"
        "  Field being one of:\n"
        "    flags sector\n"
    )
    try:
        assert run(imm, "set room") == syntax
        assert run(imm, "set room %d sector" % ROOM) == syntax
        assert run(imm, "set room 99999 sector 1") == "No such location.\n"
        assert run(imm, "set room %d sector x" % ROOM) == "Value must be numeric.\n"
        assert run(imm, "set room %d sec +5" % ROOM) == ""
        assert room.sector_type == 5
        assert run(imm, "set room %d f %d" % (ROOM, RoomFlag.DARK)) == ""
        assert room.room_flags == RoomFlag.DARK
        assert run(imm, "set room %d nosuchfield 1" % ROOM) == syntax
        assert discord.drain() == []
    finally:
        room.room_flags, room.sector_type = flags, sector
        _gone(imm)


def test_rset_refuses_a_private_room(discord, booted_world):
    """act_wiz.c do_rset 4004-4009: not the owner, not in the room, the
    room is private, and trust below IMPLEMENTOR: "That room is private
    right now."."""
    imm = make_pc(name="Rsetpriv", level=merc.MAX_LEVEL - 1, room_vnum=ROOM)
    room = _room(TEMPLE)
    owner = room.owner
    try:
        room.owner = "Somebody"
        assert run(imm, "set room %d sector 1" % TEMPLE) == "That room is private right now.\n"
        assert discord.drain() == []
    finally:
        room.owner = owner
        _gone(imm)


# --- do_sset (act_wiz.c 3248-3321) ------------------------------------------


def test_sset_reads_a_signed_value_and_says_nothing(discord, booted_world):
    """act_wiz.c do_sset 3294-3320: is_number allows a sign, so "-1"
    reaches "Value range is 0 to 100.", and "+50" is 50. A value that is
    set returns with no message. The port used isdigit() ("Value must be
    numeric.") and said "Skill set."."""
    imm = make_pc(name="Ssetimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    victim = make_pc(name="Ssetvictim", level=5, room_vnum=ROOM)
    try:
        assert run(imm, "sset ssetvictim dagger -1") == "Value range is 0 to 100.\n"
        assert run(imm, "sset ssetvictim dagger +50") == ""
        assert victim.learned["dagger"] == 50
        assert run(imm, "sset ssetvictim all 3") == ""
        assert victim.learned["armor"] == 3
        assert discord.drain() == []
    finally:
        _gone(imm, victim)


# --- do_string (act_wiz.c 3700-3860) ----------------------------------------


def test_string_smashes_tildes(discord, booted_world):
    """act_wiz.c do_string 3709: smash_tilde(argument) first, so a "~"
    becomes "-". The port kept it."""
    imm = make_pc(name="Stringimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    item.name = "stringthing"
    try:
        assert run(imm, "string obj stringthing short a ~tilde~ blade") == ""
        assert item.short_descr == "a -tilde- blade"
        assert discord.drain() == []
    finally:
        _gone(imm, item)


def test_string_spec_sets_it_with_no_message(discord, booted_world):
    """act_wiz.c do_string 3784-3797: `victim->spec_fun = spec_lookup(arg3)`
    and return, with no message; the assignment comes before the test, so
    a name that matches nothing clears the spec fun. The port added
    "spec_fun set." and kept the old spec fun on a bad name."""
    imm = make_pc(name="Stringspec", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.name = "stringmob"
    try:
        assert run(imm, "string mob stringmob spec spec_cast_mage") == ""
        assert mob.spec_fun.__name__ == "spec_cast_mage"
        assert run(imm, "string mob stringmob spec nosuchspec") == "No such spec fun.\n"
        assert mob.spec_fun is None
        assert discord.drain() == []
    finally:
        _gone(imm, mob)


def test_string_ed_puts_the_new_description_first(discord, booted_world):
    """act_wiz.c do_string 3851-3852: the new extra description goes at
    the head of obj->extra_descr, so the newest one is found first. The
    port appended it."""
    imm = make_pc(name="Stringed", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    item.name = "stringedthing"
    try:
        assert run(imm, "string obj stringedthing ed rune An old rune.") == ""
        assert run(imm, "string obj stringedthing ed rune A new rune.") == ""
        assert [ed.keyword for ed in item.extra_descr[:2]] == ["rune", "rune"]
        assert item.extra_descr[0].description == "A new rune.\n"
        assert discord.drain() == []
    finally:
        _gone(imm, item)


# --- do_oset (act_wiz.c 3864-3972) ------------------------------------------


def test_oset_takes_any_value_with_atoi(discord, booted_world):
    """act_wiz.c do_oset 3894-3896: value = atoi(arg3), which "need not be
    numeric": "abc" is 0 and "-5" is -5, and the field is set with no
    message. The port used isdigit(): it printed the syntax and set -1."""
    imm = make_pc(name="Osetimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    item.name = "osetthing"
    try:
        assert run(imm, "set obj osetthing v1 abc") == ""
        assert item.value[1] == 0
        assert run(imm, "set obj osetthing v2 -5") == ""
        assert item.value[2] == -5
        assert run(imm, "set obj osetthing level 7x") == ""
        assert item.level == 7
        assert run(imm, "set obj osetthing v0 99") == ""
        # UMIN(50, value) on value0. 50 is no weapon class; the port stores
        # a weapon's class by name, and keeps an unknown number as
        # "exotic" (stock get_weapon_sn treats both alike).
        assert item.value[0] == "exotic"
        assert discord.drain() == []
    finally:
        _gone(imm, item)


def test_oset_values_use_the_stock_numbers(discord, booted_world):
    """act_wiz.c do_oset 3901-3929: value0..value4 take stock's numbers:
    a weapon's class (merc.h WEAPON_*), a potion's spell (an sn), a drink's
    liquid (a liq_table index). The port keeps those as names, and stored
    the raw number, which nothing reads."""
    imm = make_pc(name="Osetvals", level=merc.MAX_LEVEL, room_vnum=ROOM)
    sword = spawn_item(SWORD, imm)
    sword.name = "osetsword"
    potion = spawn_item(POTION, imm)
    potion.name = "osetpotion"
    drink = spawn_item(DRINK, imm)
    drink.name = "osetdrink"
    try:
        assert run(imm, "set obj osetsword v0 %d" % merc.WEAPON_DAGGER) == ""
        assert sword.value[0] == "dagger"
        assert run(imm, "set obj osetsword v4 %d" % WeaponFlag.FLAMING) == ""
        assert sword.weapon_flags & WeaponFlag.FLAMING
        assert run(imm, "set obj osetpotion v1 %d" % _sn("bless")) == ""
        assert potion.value[1] == "bless"
        assert run(imm, "set obj osetpotion v2 -1") == ""
        assert potion.value[2] == ""
        assert run(imm, "set obj osetdrink v2 1") == ""
        assert drink.value[2] == list(const.liq_table)[1]
        assert discord.drain() == []
    finally:
        _gone(imm, sword, potion, drink)


def test_oset_extra_and_wear_set_the_flags(discord, booted_world):
    """act_wiz.c do_oset 3931-3941: "extra" sets obj->extra_flags and
    "wear" sets obj->wear_flags to the number."""
    imm = make_pc(name="Osetflags", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    item.name = "osetflagthing"
    try:
        assert run(imm, "set obj osetflagthing extra %d" % (ExtraFlag.GLOW | ExtraFlag.NO_DROP)) == ""
        assert item.extra_flags & ExtraFlag.GLOW and item.extra_flags & ExtraFlag.NO_DROP
        assert not item.extra_flags & ExtraFlag.MELT_DROP
        assert item.wear_flags & WearFlag.TAKE  # a wear flag: extra leaves it alone
        assert run(imm, "set obj osetflagthing wear %d" % (WearFlag.TAKE | WearFlag.HOLD)) == ""
        assert item.wear_flags == WearFlag.TAKE | WearFlag.HOLD
        assert item.extra_flags & ExtraFlag.GLOW  # an extra flag: wear leaves it alone
        assert run(imm, "set obj osetflagthing wear 0") == ""
        assert item.wear_flags == 0
        assert discord.drain() == []
    finally:
        _gone(imm, item)



SHOP_ITEM = 600  # given by a 'G' reset to a New Ofcol shopkeeper


def test_ostat_and_oset_treat_shop_stock_as_inventory(discord, booted_world):
    """db.c reset_area 1419 sets ITEM_INVENTORY on every object a 'G'
    reset gives a shopkeeper. The port stores that flag as
    "shop_inventory" (db.py g_e_reset; Task 16 made it "inventory"), and the stock-number converters
    read only "inventory": ostat showed "Extra bits: none" and "set obj X
    extra 0" left the flag set. ostat (1238-1240) prints the flag, extra 0
    clears it (3931-3935), and setting ITEM_INVENTORY sets the name the
    shop code reads."""
    imm = make_pc(name="Osetshop", level=merc.MAX_LEVEL, room_vnum=ROOM)
    keeper_vnum = sorted(instance.shop_templates)[0]
    keeper = spawn_mob(keeper_vnum, _room(ROOM))
    reset = types.SimpleNamespace(arg1=SHOP_ITEM, arg2=99, arg3=0, arg4=0, command="G")
    db.g_e_reset(reset, True, 0, keeper)
    item = instance.items[keeper.inventory[0]]
    item.name = "osetshopthing"
    try:
        assert item.vnum == SHOP_ITEM and item.extra_flags & ExtraFlag.INVENTORY
        extra = [line for line in run(imm, "ostat osetshopthing").split("\n") if line.startswith("Extra bits: ")]
        assert "inventory" in extra[0].split(": ", 1)[1].split()
        assert run(imm, "set obj osetshopthing extra 0") == ""
        assert not item.extra_flags & ExtraFlag.INVENTORY
        assert "Extra bits: none\n" in run(imm, "ostat osetshopthing")
        assert run(imm, "set obj osetshopthing extra %d" % ExtraFlag.INVENTORY) == ""
        assert item.extra_flags & ExtraFlag.INVENTORY
        assert "Extra bits: inventory\n" in run(imm, "ostat osetshopthing")
        assert discord.drain() == []
    finally:
        _gone(imm, item, keeper)


def test_oset_and_rset_smash_tildes_first(discord, booted_world):
    """act_wiz.c do_oset 3872 and do_rset 3984: smash_tilde(argument)
    before the words are read, so "two~handed" names "two-handed"."""
    imm = make_pc(name="Osettilde", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    item.name = "two-handed"
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.name = "two-handed"
    room = _room(ROOM)
    sector = room.sector_type
    try:
        assert run(imm, "set obj two~handed v1 5") == ""
        assert item.value[1] == 5
        imm.in_room.get(imm)
        _room(TEMPLE).put(imm)
        assert run(imm, "set room two~handed sector 4") == ""
        assert room.sector_type == 4
        assert discord.drain() == []
    finally:
        room.sector_type = sector
        _gone(imm, item, mob)

# --- do_ostat (act_wiz.c 1204-1520) -----------------------------------------


def test_ostat_finds_the_object_by_the_whole_argument(discord, booted_world):
    """act_wiz.c do_ostat 1219: get_obj_world(ch, argument), the whole
    argument. The port looked up the first word only."""
    imm = make_pc(name="Ostatwhole", level=merc.MAX_LEVEL, room_vnum=ROOM)
    both = spawn_item(SWORD, imm)
    both.name = "ostatwhole sword"
    one = spawn_item(SWORD, imm)  # newer, so found first by the first word
    one.name = "ostatwhole"
    try:
        out = run(imm, "ostat ostatwhole sword")
        assert out.startswith("Name(s): ostatwhole sword\n")
        assert discord.drain() == []
    finally:
        _gone(imm, both, one)


def test_ostat_prints_the_stock_lines_for_a_weapon(discord, booted_world):
    """act_wiz.c do_ostat 1229-1264, 1331-1388: item_name for the type;
    wear_bit_name and extra_bit_name; "Wear_loc: %d"; "Values: %d %d %d %d
    %d"; the weapon type by name. The port printed its own flag names,
    no Wear_loc, a Python list for the values, and crashed adding a
    weapon_table entry to a string."""
    imm = make_pc(name="Ostatsword", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    item.name = "ostatblade"
    item.extra_flags = ExtraFlag.GLOW | ExtraFlag.MAGIC | ExtraFlag.NO_DROP
    item.weapon_flags = WeaponFlag.FLAMING
    try:
        imm.raw_equip(item, "main_hand")
        out = run(imm, "ostat ostatblade")
        lines = out.split("\n")
        assert lines[1] == "Vnum: %d  Format: new  Type: weapon  Resets: %d" % (
            SWORD,
            item.reset_num,
        )
        # The port's wear_bit_name keeps a leading space (Task 14's).
        assert lines[4] == "Wear bits: %s" % merc.wear_bit_name(WearFlag.TAKE | WearFlag.WIELD)
        assert lines[4].endswith(" take wield")
        assert lines[5] == "Extra bits: glow magic nodrop"
        assert lines[8] == "In room: 0  In object: (none)  Carried by: Ostatsword  Wear_loc: %d" % merc.WEAR_WIELD
        assert lines[9] == "Values: 1 1 6 3 %d" % WeaponFlag.FLAMING
        assert lines[10] == "Weapon type is sword"
        assert lines[11] == "Damage is 1d6 (average 3)"
        assert lines[12] == "Damage noun is slash."
        assert lines[13] == "Weapons flags: flaming"
        assert discord.drain() == []
    finally:
        _gone(imm, item)


def test_ostat_shows_where_a_contained_object_is(discord, booted_world):
    """act_wiz.c do_ostat 1251-1258: obj->in_room, obj->in_obj and
    obj->carried_by are the object's own holders: an object in a carried
    bag is in no room and carried by no one. The port walked up to the
    bag's carrier and room, and wrote "(noone)" for no carrier."""
    imm = make_pc(name="Ostatbag", level=merc.MAX_LEVEL, room_vnum=ROOM)
    bag = spawn_item(BAG, imm)
    inner = spawn_item(SWORD, bag)
    inner.name = "ostatinner"
    floor = spawn_item(SWORD, _room(ROOM))
    floor.name = "ostatfloor"
    try:
        out = run(imm, "ostat ostatinner")
        assert "In room: 0  In object: %s  Carried by: (none)  Wear_loc: -1\n" % bag.short_descr in out
        out = run(imm, "ostat ostatfloor")
        assert "In room: %d  In object: (none)  Carried by: (none)  Wear_loc: -1\n" % ROOM in out
        assert discord.drain() == []
    finally:
        _gone(imm, inner, bag, floor)


def test_ostat_prints_a_potion_without_crashing(discord, booted_world):
    """act_wiz.c do_ostat 1270-1305: "Level %d spells of:" and each of
    value[1..4] that is a skill. The port passed two arguments to send
    (TypeError), and its loop would have read value[0] too."""
    imm = make_pc(name="Ostatpotion", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(POTION, imm)
    item.name = "ostatpotion"
    try:
        out = run(imm, "ostat ostatpotion")
        assert "Values: 6 %d %d -1 -1\n" % (_sn("armor"), _sn("cure blindness")) in out
        assert "Level 6 spells of: 'armor' 'cure blindness'.\n" in out
        assert discord.drain() == []
    finally:
        _gone(imm, item)


def test_ostat_extra_descriptions_and_unknown_affect(discord, booted_world):
    """act_wiz.c do_ostat 1410-1431: the object's own keywords, then the
    index's, each list with a space between keywords and none after the
    last, then "'\\n\\r". 1433-1518: the object's own affects (with the
    duration; an unknown kind prints "Unknown bit %d: %d"), then the
    index's affects when the object is not enchanted. The port put a space
    after every keyword and listed the object's list twice, printed the
    index affects (copied into the object) first, and the unknown case
    raised TypeError."""
    imm = make_pc(name="Ostated", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    item.name = "ostatedthing"
    try:
        run(imm, "string obj ostatedthing ed rune An old rune.")
        run(imm, "string obj ostatedthing ed mark A mark.")
        af = handler_game.AFFECT_DATA()
        af.where = 99
        af.type = "bless"
        af.level = 5
        af.duration = 3
        af.location = merc.APPLY_HITROLL
        af.modifier = 2
        af.bitvector = 4
        item.affected.append(af)
        out = run(imm, "ostat ostatedthing")
        # The object's own list ("mark rune", newest first), then the
        # index's ("sword"), with no space between the two lists.
        assert "Extra description keywords: 'mark runesword'\n" in out
        # The object's own affects with their duration, then the index's.
        assert out.endswith(
            "Affects hit roll by 2, level 5, 3 hours.\nUnknown bit 99: 4\n"
            "Affects hit roll by 1, level 1.\n"
        )
        assert discord.drain() == []
    finally:
        _gone(imm, item)


# --- do_rstat (act_wiz.c 1101-1200) -----------------------------------------


def test_rstat_lists_first_names_and_only_objects(discord, booted_world):
    """act_wiz.c do_rstat 1159-1177: " " and one_argument(name) for each
    visible character (the first word, lowercased), then " " and the first
    word of each object's name. The port printed a mob's short description
    and a player's whole name, and listed the characters again under
    Objects with their whole names in quotes."""
    imm = make_pc(name="Rstatimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.name = "rstatmob guard"
    item = spawn_item(SWORD, _room(ROOM))
    item.name = "rstatsword long"
    try:
        out = run(imm, "rstat")
        assert "\nCharacters: rstatmob rstatimm.\n" in out
        assert "\nObjects:    rstatsword notice letter.\n" in out
        assert discord.drain() == []
    finally:
        _gone(imm, mob, item)


def test_rstat_keywords_and_text_lines(discord, booted_world):
    """act_wiz.c do_rstat 1145-1157: the keywords with a space between
    them and none after the last. The area text ends in a newline in a
    stock area file, so the next line starts on its own line; the JSON
    areas lost it (wave-4 backlog item 8), so it is added back when
    missing, as act_info does."""
    imm = make_pc(name="Rstattext", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        out = run(imm, "rstat %d" % TEMPLE)
        assert "A small plaque is on this wall.\nExtra description keywords: 'plaque'.\n" in out
        assert (
            "Description: At the northern end of the temple hall is a statue and a huge altar.\nDoor: "
            in out
        )
        assert out.endswith("Description: You see the entrance to Mud School.\n")
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_ofind (act_wiz.c 1816-1863) -----------------------------------------


def test_ofind_walks_the_vnums_and_prints_the_stock_line(discord, booted_world):
    """act_wiz.c do_ofind 1844-1855: the loop runs vnum 0 upward, and each
    match prints "[%5d] %s". The port walked the templates in area load
    order and added "(name)"."""
    imm = make_pc(name="Ofindimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        from rom24 import game_utils

        expected = "".join(
            "[[%5d]] %s\n" % (vnum, template.short_descr)
            for vnum, template in sorted(instance.item_templates.items())
            if game_utils.is_name("sword", template.name)
        )
        assert run(imm, "ofind sword") == expected
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_owhere (act_wiz.c 1866-1924) ----------------------------------------


def test_owhere_walks_newest_first_and_hides_an_unseen_carrier(discord, booted_world):
    """act_wiz.c do_owhere 1887-1915: the walk is over object_list, newest
    first; "%3d) %s is carried by %s [Room %d]" (no vnum); and when the
    carrier cannot be seen, in_obj->in_room is NULL for a carried object,
    so it "is somewhere". The port walked oldest first, added the vnum,
    and walked up from the carrier to the room."""
    imm = make_pc(name="Owhereimm", level=merc.MAX_LEVEL - 1, room_vnum=ROOM)
    floor = spawn_item(SWORD, _room(ROOM))
    floor.name = "owherething"
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.invis_level = merc.MAX_LEVEL
    carried = spawn_item(SWORD, mob)
    carried.name = "owherething"
    try:
        out = run(imm, "owhere owherething")
        assert out == (
            "  1) %s is somewhere\n"
            "  2) %s is in %s [[Room %d]]\n"
            % (carried.short_descr, floor.short_descr, _room(ROOM).name, ROOM)
        )
        assert discord.drain() == []
    finally:
        _gone(imm, floor, carried, mob)


# --- do_prefix (act_wiz.c 4349-4378) ----------------------------------------


def test_prefix_works_for_a_mob(discord, booted_world):
    """recycle.c new_char 320 gives every character, a mob too, an empty
    prefix, so act_wiz.c do_prefix (4349-4378) runs for a mob (a switched
    immortal's body, or one forced). The port's Npc has no prefix:
    AttributeError."""
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.captured = []
    mob.send = lambda text: mob.captured.append(text)
    mob.trust = merc.MAX_LEVEL
    try:
        mob.interpret("prefix")
        assert mob.captured == ["You have no prefix to clear.\n"]
        mob.interpret("prefix abc")
        assert mob.prefix == "abc"
        assert discord.drain() == []
    finally:
        _gone(mob)
