"""Task 16: command-argument bugs (items 1-7) plus carry-ins (items 8-12).

Stock references: act_info.c (do_title/set_title), alias.c (do_alias /
substitute_alias), magic.c (do_cast / spell_ventriloquate), act_wiz.c
(do_ofind / do_mwhere / do_switch / do_return / do_disconnect / do_outfit),
handler.c (wiznet).
"""

import re
from types import MethodType

from helpers import make_pc, pin_range, run, spawn_mob

from rom24 import comm, handler_game, instance, merc, nanny
from rom24.flags import WizFlag


def _gone(ch):
    """Extract a spawned mob so it doesn't leak into a shared room for the
    rest of the (session-scoped) booted_world -- see "Fix round 1" in the
    task report."""
    if ch.instance_id in instance.characters:
        ch.extract(True)


# --- Item 1: set_title doubled the leading space ---------------------------


def test_title_does_not_get_double_leading_space(booted_world, discord):
    pc = make_pc(name="TitleSpacer")
    run(pc, "title Great One")
    assert pc.title == " Great One", repr(pc.title)
    assert discord.drain() == []


def test_an_empty_title_becomes_one_space_as_stock_set_title(booted_world, discord):
    """Stock act_info.c set_title 2364-2387: title[0] of "" is the NUL,
    which is not '.', ',', '!' or '?' (2374), so buf is " " + "" and the
    title is " ". The port's setter read title[0] and raised IndexError.
    No player command passes "" today (do_title and do_string refuse an
    empty argument), so the setter is called directly (wave 4 parked
    minor 1, Task 17)."""
    from rom24 import game_utils

    pc = make_pc(name="TitleEmpty")
    game_utils.set_title(pc, "")
    assert pc.title == " ", repr(pc.title)
    pc.title = ""
    assert pc.title == " ", repr(pc.title)
    assert discord.drain() == []


# --- Items 2/3/8: do_alias / substitute_alias -------------------------------


def test_alias_stores_whole_remainder_not_second_word(booted_world, discord):
    pc = make_pc(name="AliasStorer")
    run(pc, "alias gt say Good Tidings Everyone")
    assert pc.alias.get("gt") == "say Good Tidings Everyone", pc.alias
    assert discord.drain() == []


def test_alias_listing_shows_entries_without_crashing(booted_world, discord):
    pc = make_pc(name="AliasLister")
    pc.alias = {"gt": "say hi"}
    out = run(pc, "alias")
    assert "gt:  say hi" in out, out
    assert discord.drain() == []


def test_alias_reserved_words_are_blocked(booted_world, discord):
    """Stock: !str_prefix("una",arg) || !str_cmp("alias",arg) -- "una" is a
    PREFIX test, not an exact match against "unalias"."""
    pc = make_pc(name="AliasReserver")
    out1 = run(pc, "alias alias foo")
    out2 = run(pc, "alias una foo")
    out3 = run(pc, "alias unalias2 foo")
    assert "reserved" in out1.lower(), out1
    assert "reserved" in out2.lower(), out2
    assert "reserved" in out3.lower(), out3
    assert "una" not in pc.alias and "unalias2" not in pc.alias
    assert discord.drain() == []


def test_alias_substitution_cannot_start_with_delete_or_prefix(booted_world, discord):
    pc = make_pc(name="AliasDeleteBlocker")
    out1 = run(pc, "alias dd del")
    out2 = run(pc, "alias pp pre")
    assert "shall not be done" in out1.lower(), out1
    assert "shall not be done" in out2.lower(), out2
    assert "dd" not in pc.alias
    assert "pp" not in pc.alias
    assert discord.drain() == []


def test_substitute_alias_una_prefix_bypasses_lookup(booted_world, discord):
    """Stock: argument starting with "alias"/"una"/"prefix" always goes
    straight to interpret(), even if an alias happens to share that name."""
    pc = make_pc(name="AliasBypasser")
    pc.desc.character = pc
    pc.alias = {"unalias": "say should not run"}

    start = len(pc.captured)
    handler_game.substitute_alias(pc.desc, "unalias gr")
    out = "".join(pc.captured[start:])

    assert "should not run" not in out, out
    assert discord.drain() == []


def test_alias_end_to_end_define_and_run(booted_world, discord):
    """Item 8: define an alias with `alias`, then run it through
    substitute_alias and check the expanded command actually executes."""
    pc = make_pc(name="AliasEndToEnder")
    pc.desc.character = pc

    run(pc, "alias gm say Good Morning")
    assert pc.alias.get("gm") == "say Good Morning"

    start = len(pc.captured)
    handler_game.substitute_alias(pc.desc, "gm Everyone")
    out = "".join(pc.captured[start:])

    assert "You say 'Good Morning Everyone'" in out, out
    assert discord.drain() == []


# --- Fix round 1, item 3: substitute_alias length guard ---------------------


def test_substitute_alias_truncates_long_expansion(booted_world, discord):
    """Stock: an expansion longer than MAX_INPUT_LENGTH-1 (255) chars gets a
    warning and is truncated. The port used a hardcoded 500 instead of
    merc.MAX_INPUT_LENGTH (256), so a ~285-char expansion slipped through
    untruncated and unwarned."""
    pc = make_pc(name="AliasTruncater")
    pc.desc.character = pc
    pc.alias = {"x": "say " + "a" * 280}

    start = len(pc.captured)
    handler_game.substitute_alias(pc.desc, "x")
    out = "".join(pc.captured[start:])

    assert "Alias substitution too long. Truncated." in out, out
    assert discord.drain() == []


# --- Item 4: do_cast target_name / spell_ventriloquate ----------------------


def test_spell_ventriloquate_reads_target_name_not_ctx_target(booted_world, monkeypatch, discord):
    """spell_ventriloquate must read the multi-word speaker+message from
    handler_magic.target_name, not ctx.target/ctx.target_type -- the real
    fields do_cast leaves it (None / TARGET_NONE) for a TAR_IGNORE spell
    like this one.

    This calls the registered spell function with no victim and
    TARGET_NONE, as do_cast does for TAR_IGNORE. Task 19 registered the
    spell; `cast ventriloquate` itself is covered in test_stock_tables.py.
    Importing the spell module here would register it a second time.
    """
    from rom24 import const, handler_magic

    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)

    caster = make_pc(name="VentriloquistDirect", level=30, room_vnum=3001)
    mob = spawn_mob(3068, caster.in_room, level=10)
    try:
        speaker = mob.name.split()[0]
        handler_magic.target_name = "%s Hello there friend" % speaker
        spell_fun = const.skill_table["ventriloquate"].spell_fun

        spell_fun("ventriloquate", 30, caster, None, merc.TARGET_NONE)

        out = "".join(caster.captured)
        assert "Hello there friend" in out, out
        assert speaker[:1].upper() + speaker[1:] in out, out
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_cast_sets_target_name_to_whole_remainder(booted_world, monkeypatch, discord):
    """do_cast must set handler_magic.target_name to the WHOLE remainder
    after the spell name, not just the second word."""
    from rom24 import const, handler_magic

    pin_range(monkeypatch, lambda a, b: 1)  # win concentration roll
    seen = {}

    def _fake_spell_fun(sn, level, ch, vo, target):
        seen["target_name"] = handler_magic.target_name

    fake_sn = const.skill_type(
        name="fakespell",
        skill_level={"mage": 1},
        rating={"mage": 1},
        spell_fun=_fake_spell_fun,
        target=merc.TAR_IGNORE,
        minimum_position=merc.POS_STANDING,
        pgsn=None,
        slot=1,
        min_mana=0,
        beats=0,
        noun_damage="",
        msg_off="",
        msg_obj="",
    )
    # get_skill() (do_cast's concentration roll) reads const.skill_table
    # directly, not handler_magic.find_spell's result, so the fake spell
    # needs a real entry there too.
    monkeypatch.setitem(const.skill_table, "fakespell", fake_sn)

    caster = make_pc(name="CastTargetNamer", guild="mage", level=30, room_vnum=3001)
    caster.learned["fakespell"] = 100
    caster.mana = 100

    run(caster, "cast fakespell some one two three")

    assert seen["target_name"] == "some one two three", seen
    assert discord.drain() == []


# --- Item 5: do_ofind numeric argument --------------------------------------


def test_ofind_numeric_argument_does_not_crash(booted_world, discord):
    imm = make_pc(name="OfinderNumeric", level=merc.MAX_LEVEL)
    out = run(imm, "ofind 3022")
    assert discord.drain() == []
    assert out is not None


def test_ofind_finds_matching_items(booted_world, discord):
    imm = make_pc(name="OfinderMatch", level=merc.MAX_LEVEL)
    out = run(imm, "ofind sword")
    assert "No objects by that name." not in out, out
    assert discord.drain() == []


# --- Item 6/8/12: do_outfit --------------------------------------------------
# (the real-outcome rewrite lives in test_argument_case.py's
# test_outfit_equips_banner_vest_weapon_and_shield, next to the other
# argument-case tests it replaced)


def test_outfit_equips_directly_bypassing_can_equip_refusals(booted_world, discord, monkeypatch):
    """Item 12: do_outfit must equip the way stock equip_char does -- directly,
    with none of wear_obj's weight/two-hand/level refusal checks."""
    pc = make_pc(name="OutfitDirect", level=1)
    monkeypatch.setattr(pc, "can_equip", lambda *a, **k: False)

    run(pc, "outfit")

    assert pc.slots.light is not None
    assert pc.slots.body is not None
    assert pc.slots.main_hand is not None
    assert pc.slots.off_hand is not None
    assert discord.drain() == []


# --- Item 7: do_mwhere substring vs is_name ---------------------------------


def test_mwhere_uses_prefix_matching_not_substring(booted_world, discord):
    imm = make_pc(name="MwhererPrefix", level=merc.MAX_LEVEL, room_vnum=3001)
    mob = spawn_mob(3068, imm.in_room)  # name: "cityguard guard"
    try:
        out = run(imm, "mwhere ard")

        assert "You didn't find any" in out, out
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_mwhere_no_argument_skips_unmatched_descriptors(booted_world, discord, monkeypatch):
    """Fix round 1, item 4: the "in the body of"/plain line must be nested
    inside the visibility/connected check, not run for every descriptor."""
    imm = make_pc(name="MwhererLister", level=merc.MAX_LEVEL)
    visible = make_pc(name="MwhererVisible", level=1)

    d_unmatched = _SocketedDesc(None, 1)  # no character -> fails the check
    d_visible = _SocketedDesc(visible, 2)

    monkeypatch.setattr(merc, "descriptor_list", [d_unmatched, d_visible])

    out = run(imm, "mwhere")

    assert out.count("is in") == 1, out
    assert "MwhererVisible" in out, out
    assert discord.drain() == []


# --- Item 9: do_switch / do_return rebind output ----------------------------


class _FakeDesc:
    def __init__(self, character):
        self.character = character
        self.original = None
        self.snoop_by = None
        self.sent = []

    def send(self, text):
        self.sent.append(text)

    def is_connected(self, state):
        # This stays on a session-scoped PC's `.desc` after the test ends
        # (booted_world is session-scoped); background tick code (e.g.
        # update.weather_update) calls this on every player's desc, so it
        # must not raise.
        return False


def test_switch_binds_output_and_return_restores_it(booted_world, discord):
    imm = make_pc(name="Switcher", level=merc.MAX_LEVEL)
    mob = spawn_mob(3068, imm.in_room, level=10)
    try:
        d = _FakeDesc(imm)
        imm.desc = d

        run(imm, "switch %s" % mob.name.split()[0])

        assert d.character is mob
        assert d.original is imm
        assert mob.send == d.send
        assert "send" not in vars(imm)
        assert "Ok.\n" in d.sent

        # The switched mob runs 'return' through its own interpret, the way
        # the real nanny loop dispatches interpret(d->character, ...).
        mob.interpret("return")

        assert d.character is imm
        assert d.original is None
        assert imm.send == d.send
        assert "send" not in vars(mob)
        assert any("return to your original body" in s for s in d.sent)
        assert discord.drain() == []
    finally:
        _gone(mob)


# --- Item 10: do_disconnect <number> ----------------------------------------


class _NumberedDesc:
    def __init__(self, fileno):
        self.fileno = fileno
        self.character = None
        self.original = None
        self.snoop_by = None

    def is_connected(self, state):
        return False


def test_disconnect_by_descriptor_number(booted_world, discord, monkeypatch):
    closed = []
    monkeypatch.setattr(comm, "close_socket", lambda d: closed.append(d))

    imm = make_pc(name="Disconnector", level=merc.MAX_LEVEL)
    target = _NumberedDesc(42)
    monkeypatch.setattr(merc, "descriptor_list", [target])

    out = run(imm, "disconnect 42")

    assert closed == [target]
    assert "Ok." in out, out
    assert discord.drain() == []


# --- Fix round 1, item 2: do_sockets never printed the descriptor number ---


class _SocketedDesc:
    def __init__(self, character, fileno):
        self.character = character
        self.original = None
        self.snoop_by = None
        self.fileno = fileno
        self.host = "1.2.3.4"
        self.connected = MethodType(nanny.con_playing, self)

    def is_connected(self, state):
        return self.connected == MethodType(state, self)


def test_sockets_prints_descriptor_number_matching_disconnect(booted_world, discord, monkeypatch):
    """The number `sockets` prints for a connection must be the same number
    `disconnect <n>` compares against (d.fileno)."""
    imm = make_pc(name="SocketsLister", level=merc.MAX_LEVEL)
    victim = make_pc(name="SocketsVictim", level=1)
    d = _SocketedDesc(victim, 77)
    victim.desc = d
    monkeypatch.setattr(merc, "descriptor_list", [d])

    out = run(imm, "sockets")
    match = re.search(r"\[\s*(\d+)\s+\d+\]", out)
    assert match, out
    assert int(match.group(1)) == 77, out
    assert "1 user" in out, out

    out2 = run(imm, "disconnect %d" % int(match.group(1)))

    assert "Ok." in out2, out2
    assert d not in merc.descriptor_list
    assert discord.drain() == []


# --- Fix round 2, item 1: do_sockets visibility + d.original name ----------


def test_sockets_hides_invisible_connection_even_when_original_name_matches(booted_world, discord, monkeypatch):
    """Visibility must gate the WHOLE entry, including the d.original
    name-match branch -- stock is one chain, `A and B and (C or D or E)`,
    not `(A and B and C) or E`, which would let a name match on the
    switched-from original bypass the can_see check on the active body."""
    # Needs enough trust to run `sockets` (level L4) at all, but still
    # lower trust than the wizinvis target below.
    viewer = make_pc(name="SocketsMortalViewer", level=merc.L4)
    original = make_pc(name="SocketsSwitchedOriginal", level=merc.MAX_LEVEL)
    mob = spawn_mob(3068, original.in_room, level=10)
    try:
        # The active body (the mob, while switched) is wizinvis to a
        # mortal -- same mechanism do_invis uses (Living.can_see checks
        # self.trust < victim.invis_level).
        mob.invis_level = merc.MAX_LEVEL

        d = _SocketedDesc(mob, 11)
        d.original = original
        monkeypatch.setattr(merc, "descriptor_list", [d])

        out = run(viewer, "sockets SocketsSwitchedOriginal")

        assert "SocketsSwitchedOriginal" not in out, out
        assert "No one by that name is connected." in out, out
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_sockets_switched_connection_shows_original_name(booted_world, discord, monkeypatch):
    """Stock act_wiz.c do_sockets: d->original ? d->original->name :
    d->character->name -- a switched connection lists the ORIGINAL's name,
    not the mob's."""
    viewer = make_pc(name="SocketsLister2", level=merc.MAX_LEVEL)
    original = make_pc(name="SocketsOriginalName", level=merc.MAX_LEVEL)
    mob = spawn_mob(3068, original.in_room, level=10)
    try:
        d = _SocketedDesc(mob, 12)
        d.original = original
        monkeypatch.setattr(merc, "descriptor_list", [d])

        out = run(viewer, "sockets")

        assert "SocketsOriginalName@1.2.3.4" in out, out
        assert discord.drain() == []
    finally:
        _gone(mob)


# --- Item 11: wiznet prefix flag --------------------------------------------


class _WizDesc:
    def __init__(self, character):
        self.character = character
        self.original = None

    def is_connected(self, state):
        return True


def test_wiznet_prefix_only_for_recipients_with_it_set(booted_world, discord, monkeypatch):
    sender = make_pc(name="WizSender", level=merc.MAX_LEVEL)
    with_prefix = make_pc(name="WizWithPrefix", level=merc.MAX_LEVEL)
    without_prefix = make_pc(name="WizWithoutPrefix", level=merc.MAX_LEVEL)

    for ch in (with_prefix, without_prefix):
        ch.wiznet |= WizFlag.ON
    with_prefix.wiznet |= WizFlag.PREFIX

    d1 = _WizDesc(with_prefix)
    d2 = _WizDesc(without_prefix)
    monkeypatch.setattr(merc, "descriptor_list", [d1, d2])

    handler_game.wiznet("Test message", sender, None, 0, 0, 0)

    out1 = "".join(with_prefix.captured)
    out2 = "".join(without_prefix.captured)

    assert "--> " in out1, out1
    assert "--> " not in out2, out2
    assert not without_prefix.wiznet & WizFlag.PREFIX
    assert discord.drain() == []


# --- Item 8: case-preservation coverage for smote/pmote/bamfin/bamfout ------


def test_smote_keeps_mixed_case(booted_world, discord):
    pc = make_pc(name="SmoteCaser", level=merc.MAX_LEVEL)
    out = run(pc, "smote SmoteCaser does a Cartwheel")
    assert "SmoteCaser does a Cartwheel" in out, out
    assert discord.drain() == []


def test_pmote_keeps_mixed_case(booted_world, discord):
    pc = make_pc(name="PmoteCaser", level=10)
    out = run(pc, "pmote Waves Happily")
    assert "Waves Happily" in out, out
    assert discord.drain() == []


def test_bamfin_keeps_mixed_case(booted_world, discord):
    pc = make_pc(name="BamfinCaser", level=merc.L8)
    out = run(pc, "poofin BamfinCaser Appears In A Puff Of Smoke")
    assert "BamfinCaser Appears In A Puff Of Smoke" in out, out
    assert pc.bamfin == "BamfinCaser Appears In A Puff Of Smoke"
    assert discord.drain() == []


def test_bamfout_keeps_mixed_case(booted_world, discord):
    pc = make_pc(name="BamfoutCaser", level=merc.L8)
    out = run(pc, "poofout BamfoutCaser Vanishes In A Puff Of Smoke")
    assert "BamfoutCaser Vanishes In A Puff Of Smoke" in out, out
    assert pc.bamfout == "BamfoutCaser Vanishes In A Puff Of Smoke"
    assert discord.drain() == []


# --- Fix round 1, item 5: three crash bugs found during Task 18 ------------


def test_pmote_does_not_crash_when_name_appears_in_text(booted_world, discord):
    """do_pmote called mass_replace(pstr, pdict) with its arguments
    swapped -- pdict.items() ran on a str and crashed whenever a viewer's
    name appeared in the pmote text."""
    pc = make_pc(name="Pmoter", level=10, room_vnum=3001)
    make_pc(name="PmoteViewer", level=10, room_vnum=3001)

    run(pc, "pmote waves at PmoteViewer")

    assert discord.drain() == []


# --- Fix round 2, item 2: do_pmote must port stock's splice exactly -------


def test_pmote_splices_name_to_you(booted_world, discord):
    """Stock act_comm.c do_pmote: the viewer's own name in the text becomes
    "you", with no extra whitespace."""
    pc = make_pc(name="PmoteSplicer", level=10, room_vnum=3001)
    viewer = make_pc(name="Bob", level=10, room_vnum=3001)

    run(pc, "pmote pokes Bob")

    out = "".join(viewer.captured)
    assert "PmoteSplicer pokes you" in out, out
    assert "Bob" not in out, out
    assert discord.drain() == []


def test_pmote_apostrophe_s_becomes_your(booted_world, discord):
    """Stock's splice turns a name followed by "'s" into "your" (the
    apostrophe becomes "r", and the trailing "s" is dropped)."""
    pc = make_pc(name="PmoteSplicer2", level=10, room_vnum=3001)
    viewer = make_pc(name="Carol", level=10, room_vnum=3001)

    run(pc, "pmote pokes Carol's hat")

    out = "".join(viewer.captured)
    assert "PmoteSplicer2 pokes your hat" in out, out
    assert "Carol" not in out, out
    assert discord.drain() == []


def test_pmote_plain_act_when_name_not_present(booted_world, discord):
    """When the viewer's name is nowhere in the text, stock sends the
    unspliced argument verbatim (plain act, no "you" substitution)."""
    pc = make_pc(name="PmoteSplicer3", level=10, room_vnum=3001)
    viewer = make_pc(name="Dave", level=10, room_vnum=3001)

    run(pc, "pmote waves happily")

    out = "".join(viewer.captured)
    assert "PmoteSplicer3 waves happily" in out, out
    assert discord.drain() == []


def test_clantalk_does_not_crash_with_another_clan_member_online(booted_world, discord, monkeypatch):
    """do_clantalk called merc.act, which does not exist -- AttributeError
    whenever another clan member was online to receive the message."""
    sender = make_pc(name="ClanTalkerA", level=10)
    listener = make_pc(name="ClanTalkerB", level=10)
    sender.clan = "rom"
    listener.clan = "rom"

    d = _SocketedDesc(listener, 9)
    monkeypatch.setattr(merc, "descriptor_list", [d])

    out = run(sender, "clan Hello clanmates")

    assert "You clan 'Hello clanmates'" in out, out
    assert discord.drain() == []


def test_transfer_all_does_not_crash_and_moves_everyone(booted_world, discord, monkeypatch):
    """`transfer all` built a 1-tuple against a 2-placeholder format string
    (TypeError) and, separately, called the recursive do_transfer with two
    positional arguments instead of the one combined string stock builds."""
    imm = make_pc(name="TransferAll", level=merc.MAX_LEVEL)
    victim = make_pc(name="TransferVictim", level=1, room_vnum=3001)
    assert victim.in_room is not imm.in_room

    d = _SocketedDesc(victim, 5)
    monkeypatch.setattr(merc, "descriptor_list", [d])

    run(imm, "transfer all")

    assert victim.in_room is imm.in_room
    assert discord.drain() == []
