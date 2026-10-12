"""Parity wave 4, Task 2: stock text by default, port extras behind
settings toggles, and two stock bugs fixed as the owner ruled
(.superpowers/sdd/2026-10-12-parity-wave-4/task-2-brief.md).

Each test below pins one backlog item from
docs/superpowers/plans/2026-10-09-parity-wave-4-backlog.md: 1, 4, 6, 10, 15,
19 and 24.
"""
from helpers import _room, corpse_in_room, make_pc, run, spawn_item, spawn_mob
from rom24 import instance, merc, prog_triggers, settings

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068
VEST = merc.OBJ_VNUM_SCHOOL_VEST
SHIELD = merc.OBJ_VNUM_SCHOOL_SHIELD


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


# --- Backlog item 1: SHOW_DAMAGE_NUMBERS ------------------------------------


def test_damage_lines_have_no_number_by_default(booted_world, discord):
    """fight.c dam_message (1967-2079) has no damage number in its text.
    SHOW_DAMAGE_NUMBERS is a port extra, off by default."""
    from rom24 import fight

    pc = make_pc(name="Damnum", room_vnum=ROOM)
    guard = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        fight.dam_message(pc, guard, 10, fight.TYPE_HIT, False)
        assert pc.captured[-1] == "You hit the cityguard.\n"
        assert discord.drain() == []
    finally:
        _gone(pc, guard)


def test_damage_lines_show_a_number_when_the_toggle_is_on(booted_world, discord, monkeypatch):
    from rom24 import fight

    monkeypatch.setattr(settings, "SHOW_DAMAGE_NUMBERS", True)
    pc = make_pc(name="Damnumon", room_vnum=ROOM)
    guard = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        fight.dam_message(pc, guard, 10, fight.TYPE_HIT, False)
        assert pc.captured[-1] == "You hit the cityguard. (10)\n"
        assert discord.drain() == []
    finally:
        _gone(pc, guard)


# --- Backlog item 24: DETAILED_INVALID_COMMANDS -----------------------------


def test_unknown_command_says_huh_by_default(booted_world, discord):
    """interp.c 457: an unknown command gives "Huh?\\n".
    DETAILED_INVALID_COMMANDS is a port extra, off by default."""
    pc = make_pc(name="Huhdefault", room_vnum=ROOM)
    try:
        assert run(pc, "xyzzy") == "Huh?\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_unknown_command_names_itself_when_the_toggle_is_on(booted_world, discord, monkeypatch):
    """handler_pc.py:1034-1038: with DETAILED_INVALID_COMMANDS on, a player
    (not a mob) gets "Huh? '<word>' is not a valid command." instead of
    stock's "Huh?". That line has no trailing newline (unlike the stock
    text), so the prompt's blank line follows it directly."""
    monkeypatch.setattr(settings, "DETAILED_INVALID_COMMANDS", True)
    pc = make_pc(name="Huhon", room_vnum=ROOM)
    try:
        assert run(pc, "xyzzy") == "Huh? 'xyzzy' is not a valid command."
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- Backlog item 6: LOOK_CONTAINER_SHOWS_CONTENTS --------------------------


def test_bare_look_at_a_container_shows_its_description_by_default(booted_world, discord):
    """act_info.c 1111-1198: a bare 'look <container>' falls through to the
    name-match loop and shows the item's own long description. It does not
    list the container's contents. LOOK_CONTAINER_SHOWS_CONTENTS is a port
    extra, off by default."""
    pc = make_pc(name="Lookdefault", level=merc.MAX_LEVEL, room_vnum=ROOM)
    room = pc.in_room
    guard = spawn_mob(CITYGUARD, room)
    try:
        run(pc, "slay %s" % guard.name.split()[0])
        corpse = corpse_in_room(room)
        assert corpse is not None, "slay left no corpse"
        out = run(pc, "look corpse")
        assert out == corpse.description + "\n"
        assert "holds" not in out.lower()
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_bare_look_at_a_container_lists_contents_when_the_toggle_is_on(
    booted_world, discord, monkeypatch
):
    monkeypatch.setattr(settings, "LOOK_CONTAINER_SHOWS_CONTENTS", True)
    pc = make_pc(name="Lookon", level=merc.MAX_LEVEL, room_vnum=ROOM)
    room = pc.in_room
    guard = spawn_mob(CITYGUARD, room)
    try:
        run(pc, "slay %s" % guard.name.split()[0])
        corpse = corpse_in_room(room)
        assert corpse is not None, "slay left no corpse"
        out = run(pc, "look corpse")
        assert "holds" in out.lower()
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- Backlog item 10: REMOVE_ALL ---------------------------------------------


def test_remove_all_is_not_a_keyword_by_default(booted_world, discord):
    """act_obj.c do_remove (1713-1734) has no "all" keyword: "remove all"
    just looks for a worn item literally named "all" and fails.
    REMOVE_ALL is a port extra, off by default."""
    pc = make_pc(name="Removedefault", room_vnum=ROOM)
    vest = spawn_item(VEST, pc)
    try:
        run(pc, "wear vest")
        assert pc.equipped.get("body") is not None
        out = run(pc, "remove all")
        assert out == "You do not have that item.\n"
        assert pc.equipped.get("body") is not None
        assert discord.drain() == []
    finally:
        _gone(vest, pc)


def test_remove_all_takes_everything_off_when_the_toggle_is_on(
    booted_world, discord, monkeypatch
):
    monkeypatch.setattr(settings, "REMOVE_ALL", True)
    pc = make_pc(name="Removeon", room_vnum=ROOM)
    vest = spawn_item(VEST, pc)
    shield = spawn_item(SHIELD, pc)
    try:
        run(pc, "wear vest")
        run(pc, "wear shield")
        assert any(pc.equipped.values())
        run(pc, "remove all")
        assert not any(pc.equipped.values())
        assert discord.drain() == []
    finally:
        _gone(vest, shield, pc)


# --- Backlog item 15: smote resets its match count per listener ------------


def test_smote_resets_matches_for_each_listener(booted_world, discord):
    """Owner ruling 2026-10-12: smote resets its match count for each
    listener, so each listener's own name becomes "you" in their copy and
    another listener's name in the text stays as typed. See
    src/packs/core/commands/do_smote.py for the stock citation."""
    actor = make_pc(name="Rulingamy", level=merc.MAX_LEVEL, room_vnum=ROOM)
    cy = make_pc(name="Rulingcy", level=5, room_vnum=ROOM)
    bob = make_pc(name="Rulingbob", level=5, room_vnum=ROOM)  # newest: first
    try:
        run(actor, "smote Rulingamy hugs Rulingcy and Rulingbob")
        assert bob.captured[-1] == "Rulingamy hugs Rulingcy and you\n"
        assert cy.captured[-1] == "Rulingamy hugs you and Rulingbob\n"
        assert discord.drain() == []
    finally:
        _gone(actor, cy, bob)


# --- Backlog item 19: stroke and conspire get corrected strings ------------


def test_stroke_and_conspire_have_corrected_strings(booted_world):
    """socials.json carried a stray '#' sentinel (no message) for stroke's
    others_auto, and conspire's self-target strings in the wrong fields.
    Owner ruling 2026-10-12 fixes both; src/areas/_global/socials.json."""
    socials = {s.name: s for s in merc.social_list}

    stroke = socials["stroke"]
    assert stroke.others_auto == ""

    conspire = socials["conspire"]
    assert conspire.char_not_found == ""
    assert conspire.char_auto == "Even you conspire against yourself."
    assert (
        conspire.others_auto
        == "$n is paranoid enough to distrust even $mself."
    )


# --- Backlog item 4: the Midgaard wizard's demo progs are removed ----------


def test_midgaard_wizard_has_no_demo_progs(booted_world, discord):
    room_id = instance.instances_by_room[merc.ROOM_VNUM_SCHOOL][0]
    room = instance.global_instances[room_id]
    pc = make_pc(name="Nodemoprog", room_vnum=merc.ROOM_VNUM_SCHOOL)
    wizard = spawn_mob(3000, room)
    try:
        out = run(pc, "say hello")
        assert "arcane" not in out.lower()
        assert prog_triggers._speech.get(3000) is None
        assert prog_triggers._greet.get(3000) is None
        assert prog_triggers._give.get(3000) is None
        assert prog_triggers._death.get(3000) is None
        assert prog_triggers._random.get(3000) is None
        assert discord.drain() == []
    finally:
        _gone(wizard, pc)


def test_fire_random_draws_nothing_without_progs(booted_world, monkeypatch):
    """A mob with no registered @on_random handler draws no random number
    from npc_update()'s call to fire_random. Counting RNG draws with the
    real fire_random gives the same count as with fire_random patched to a
    no-op.

    The mob is isolated (area.empty, no spec_fun, ACT_UPDATE_ALWAYS off) so
    fire_random's call is the only thing npc_update() can draw from for it
    (update.py 298-299 continues right after fire_random)."""
    import random as random_module

    from rom24 import update

    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.spec_fun = None
    mob.act.rem_bit(merc.ACT_UPDATE_ALWAYS)
    monkeypatch.setattr(instance, "characters", {mob.instance_id: mob})
    monkeypatch.setattr(mob.in_area, "empty", True)

    assert prog_triggers._random.get(mob.vnum) is None

    counter = {"n": 0}
    real_randint = random_module.randint
    real_getrandbits = random_module.getrandbits

    def randint(*args, **kwargs):
        counter["n"] += 1
        return real_randint(*args, **kwargs)

    def getrandbits(*args, **kwargs):
        counter["n"] += 1
        return real_getrandbits(*args, **kwargs)

    monkeypatch.setattr(random_module, "randint", randint)
    monkeypatch.setattr(random_module, "getrandbits", getrandbits)

    try:
        update.npc_update()
        real_count = counter["n"]

        counter["n"] = 0
        monkeypatch.setattr(prog_triggers, "fire_random", lambda npc: None)
        update.npc_update()
        noop_count = counter["n"]

        assert real_count == noop_count == 0
    finally:
        _gone(mob)
