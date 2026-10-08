"""Task 18: act() formats the message separately for each recipient.

Stock comm.c act_new builds ``buf`` for each recipient from the untouched
``format``. It substitutes $n / $N with PERS(ch, to) and $p / $P with
can_see_obj(to, obj), so each viewer sees what that viewer can see. Then it
capitalizes the first letter of that recipient's text.

The port reassigned ``format`` inside the per-recipient loop. After the first
recipient, the $ codes were already gone, so everyone got the first viewer's
text.

The per-viewer tests run in both recipient orders: the viewer who can see
goes first, then the viewer who cannot see goes first.

Round 2 (the rest of act_new):
- TO_VICT sends to the victim in the victim's own room (stock:
  ``to = vch->in_room->people``), not in the actor's room.
- $d is the first word of arg2, or "door" when arg2 is empty.
- One pass over the format. Substituted text is copied and never scanned
  again, so a player who types "$n" in say / tell / emote / gossip sees "$n".
- A bad code or a trailing "$" prints " <@@@> " and does not raise.
- The pronoun index is clamped: URANGE(0, sex, 2).
"""
from types import SimpleNamespace

import pytest

from helpers import make_pc, run, spawn_item
from rom24 import handler_game, instance, merc

ITEM_VNUM = 3032  # a plain item (no glow, no light), short_descr starts lowercase

ORDERS = ["seer_first", "blind_first"]


def _empty_lit_room():
    """A lit room with nobody in it. Then the test's own people are the
    only recipients, in a known order."""
    return next(
        room.vnum
        for room in instance.rooms.values()
        if 3000 <= room.vnum < 3100 and not room.people and not room.is_dark()
    )


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


def _viewers(order, room_vnum, tag):
    """Make two viewers in the given recipient order. The seer has detect
    invis; the blind viewer does not."""
    made = {}
    for who in (("seer", "blind") if order == "seer_first" else ("blind", "seer")):
        made[who] = make_pc(name="Act%s%s" % (who.capitalize(), tag), room_vnum=room_vnum)
    made["seer"].affected_by.set_bit(merc.AFF_DETECT_INVIS)
    return made["seer"], made["blind"]


def _heard(*chars):
    return ["".join(ch.captured) for ch in chars]


@pytest.mark.parametrize("order", ORDERS)
def test_dollar_n_is_substituted_per_viewer(booted_world, discord, order):
    room_vnum = _empty_lit_room()
    actor = make_pc(name="Actsmiler" + order[0], room_vnum=room_vnum)
    seer, blind = _viewers(order, room_vnum, "N" + order[0])
    actor.affected_by.set_bit(merc.AFF_INVISIBLE)
    try:
        assert seer.can_see(actor) and not blind.can_see(actor)
        for ch in (actor, seer, blind):
            ch.captured.clear()

        handler_game.act("$n smiles.", actor, None, None, merc.TO_ROOM)

        assert _heard(seer, blind) == [
            "%s smiles.\n" % actor.name,
            # Stock buf[0] = UPPER(buf[0]): "someone" starts the line.
            "Someone smiles.\n",
        ]
        assert _heard(actor) == [""]  # TO_ROOM skips ch
        assert discord.drain() == []
    finally:
        for ch in (actor, seer, blind):
            _gone(ch)


@pytest.mark.parametrize("order", ORDERS)
def test_dollar_p_is_substituted_per_viewer(booted_world, discord, order):
    room_vnum = _empty_lit_room()
    actor = make_pc(name="Actholder" + order[0], room_vnum=room_vnum)
    seer, blind = _viewers(order, room_vnum, "P" + order[0])
    item = spawn_item(ITEM_VNUM, actor)
    item.flags.invis = True
    try:
        assert item.short_descr[:1].islower()
        assert seer.can_see_item(item) and not blind.can_see_item(item)
        for ch in (actor, seer, blind):
            ch.captured.clear()

        handler_game.act("$p glows.", actor, item, None, merc.TO_ROOM)

        shown = item.short_descr[:1].upper() + item.short_descr[1:]
        assert _heard(seer, blind) == [
            "%s glows.\n" % shown,
            "Something glows.\n",
        ]
        assert _heard(actor) == [""]
        assert discord.drain() == []
    finally:
        for ch in (actor, seer, blind):
            _gone(ch)
        if item.instance_id in instance.items:
            item.extract()


@pytest.mark.parametrize("order", ORDERS)
def test_victim_codes_per_viewer_and_notvict_skips_both(booted_world, discord, order):
    """$N is PERS(vch, to): it depends on the viewer. $E / $M / $S (and
    $e / $m / $s) come from sex alone in stock, with no visibility check, so
    every viewer gets the same pronouns."""
    room_vnum = _empty_lit_room()
    actor = make_pc(name="Actpoker" + order[0], room_vnum=room_vnum)
    victim = make_pc(name="Actpoked" + order[0], room_vnum=room_vnum)
    seer, blind = _viewers(order, room_vnum, "V" + order[0])
    actor.sex = 1
    victim.sex = 2
    victim.affected_by.set_bit(merc.AFF_INVISIBLE)
    try:
        assert seer.can_see(victim) and not blind.can_see(victim)
        assert seer.can_see(actor) and blind.can_see(actor)
        for ch in (actor, victim, seer, blind):
            ch.captured.clear()

        handler_game.act(
            "$N glares at $n. $E frowns at $m, $S hand on $s collar; $n ignores $M.",
            actor,
            None,
            victim,
            merc.TO_NOTVICT,
        )

        tail = "glares at %s. she frowns at him, her hand on his collar; %s ignores her.\n" % (
            actor.name,
            actor.name,
        )
        assert _heard(seer, blind) == [
            "%s %s" % (victim.name, tail),
            "Someone %s" % tail,
        ]
        # TO_NOTVICT skips both ch and the victim.
        assert _heard(actor, victim) == ["", ""]
        assert discord.drain() == []
    finally:
        for ch in (actor, victim, seer, blind):
            _gone(ch)


# --- Round 2: TO_VICT reaches the victim's room ------------------------------


def test_transfer_tells_the_moved_victim(booted_world, discord):
    """do_transfer moves the victim, then acts TO_VICT. The victim is no
    longer in the immortal's room. Stock still reaches the victim, because
    act_new walks vch->in_room->people for TO_VICT."""
    imm = make_pc(name="Acttransimm", room_vnum=_empty_lit_room(), level=merc.MAX_LEVEL)
    victim = make_pc(name="Acttransvic", room_vnum=_empty_lit_room())
    dest = _empty_lit_room()
    try:
        assert dest not in (imm.in_room.vnum, victim.in_room.vnum)
        victim.captured.clear()

        run(imm, "transfer Acttransvic %d" % dest)

        assert victim.in_room.vnum == dest
        assert "Acttransimm has transferred you.\n" in victim.captured, victim.captured
        assert discord.drain() == []
    finally:
        _gone(imm)
        _gone(victim)


def test_tell_reaches_a_player_in_another_room(booted_world, discord):
    teller = make_pc(name="Acttellfar", room_vnum=_empty_lit_room())
    hearer = make_pc(name="Acthearfar", room_vnum=_empty_lit_room())
    try:
        assert teller.in_room is not hearer.in_room
        hearer.captured.clear()

        out = run(teller, "tell Acthearfar hello there")

        assert "You tell Acthearfar 'hello there'" in out, out
        assert "".join(hearer.captured) == "Acttellfar tells you 'hello there'\n"
        assert discord.drain() == []
    finally:
        _gone(teller)
        _gone(hearer)


def test_to_vict_skips_everyone_but_the_victim(booted_world, discord):
    room_vnum = _empty_lit_room()
    actor = make_pc(name="Actvictactor", room_vnum=room_vnum)
    bystander = make_pc(name="Actvictbyst", room_vnum=room_vnum)
    victim = make_pc(name="Actvictvict", room_vnum=_empty_lit_room())
    try:
        for ch in (actor, bystander, victim):
            ch.captured.clear()

        handler_game.act("$n pokes you from afar.", actor, None, victim, merc.TO_VICT)
        # TO_VICT with vch == ch reaches nobody.
        handler_game.act("$n pokes $mself.", actor, None, actor, merc.TO_VICT)

        assert _heard(actor, bystander, victim) == ["", "", "Actvictactor pokes you from afar.\n"]
        assert discord.drain() == []
    finally:
        for ch in (actor, bystander, victim):
            _gone(ch)


# --- Round 2: $d --------------------------------------------------------------


@pytest.mark.parametrize(
    "keyword, shown",
    [
        ("gate wooden", "gate"),  # one_argument: the first word only
        ("Gate", "gate"),  # one_argument lowercases
        ("'iron gate' x", "iron gate"),  # one_argument honors quotes
        ("", "door"),
        (None, "door"),
    ],
)
def test_dollar_d_is_the_first_word_or_door(booted_world, discord, keyword, shown):
    room_vnum = _empty_lit_room()
    actor = make_pc(name="Actdooractor", room_vnum=room_vnum)
    viewer = make_pc(name="Actdoorview", room_vnum=room_vnum)
    try:
        viewer.captured.clear()

        handler_game.act("$n opens the $d.", actor, None, keyword, merc.TO_ROOM)

        assert _heard(viewer) == ["Actdooractor opens the %s.\n" % shown]
        assert discord.drain() == []
    finally:
        _gone(actor)
        _gone(viewer)


# --- Round 2: player text is never scanned for codes -------------------------

TYPED = "$n has $p and $N, $e $t$"


def _speaker_and_listener(tag):
    room_vnum = _empty_lit_room()
    speaker = make_pc(name="Actspeak" + tag, room_vnum=room_vnum)
    listener = make_pc(name="Actlisten" + tag, room_vnum=room_vnum)
    for ch in (speaker, listener):
        ch.captured.clear()
    return speaker, listener


def test_say_prints_typed_codes_literally(booted_world, discord):
    speaker, listener = _speaker_and_listener("say")
    try:
        out = run(speaker, "say " + TYPED)

        assert out == "You say '%s'\n" % TYPED
        assert _heard(listener) == ["Actspeaksay says '%s'\n" % TYPED]
        assert discord.drain() == []
    finally:
        _gone(speaker)
        _gone(listener)


def test_tell_prints_typed_codes_literally(booted_world, discord):
    speaker, listener = _speaker_and_listener("tell")
    try:
        out = run(speaker, "tell Actlistentell " + TYPED)

        assert out == "You tell Actlistentell '%s'\n" % TYPED
        assert _heard(listener) == ["Actspeaktell tells you '%s'\n" % TYPED]
        assert discord.drain() == []
    finally:
        _gone(speaker)
        _gone(listener)


def test_emote_prints_typed_codes_literally(booted_world, discord):
    speaker, listener = _speaker_and_listener("emote")
    try:
        out = run(speaker, "emote " + TYPED)

        assert out == "Actspeakemote %s\n" % TYPED
        assert _heard(listener) == ["Actspeakemote %s\n" % TYPED]
        assert discord.drain() == []
    finally:
        _gone(speaker)
        _gone(listener)


def test_gossip_prints_typed_codes_literally(booted_world, discord, monkeypatch):
    speaker, listener = _speaker_and_listener("gossip")
    playing = SimpleNamespace(character=listener, original=None, is_connected=lambda state: True)
    monkeypatch.setattr(merc, "descriptor_list", [playing])
    try:
        out = run(speaker, "gossip " + TYPED)

        assert out == "You gossip '%s'\n" % TYPED
        assert _heard(listener) == ["Actspeakgossip gossips '%s'\n" % TYPED]
        assert discord.drain() == []
    finally:
        _gone(speaker)
        _gone(listener)


# --- Round 2: bad codes and bad sex values do not raise -----------------------


def test_bad_codes_print_the_stock_marker(booted_world, discord):
    room_vnum = _empty_lit_room()
    actor = make_pc(name="Actbadcode", room_vnum=room_vnum)
    viewer = make_pc(name="Actbadview", room_vnum=room_vnum)
    try:
        viewer.captured.clear()

        # $z is not a code; a lone "$" ends the format; $N needs arg2; $p
        # needs an object in arg1.
        handler_game.act("$n: $z, $N, $p, end $", actor, None, None, merc.TO_ROOM)

        bad = " <@@@> "
        assert _heard(viewer) == ["Actbadcode: %s, %s, %s, end %s\n" % (bad, bad, bad, bad)]
        assert discord.drain() == []
    finally:
        _gone(actor)
        _gone(viewer)


@pytest.mark.parametrize("sex, pronouns", [(5, "she her her"), (-1, "it it its")])
def test_pronoun_sex_is_clamped(booted_world, discord, sex, pronouns):
    room_vnum = _empty_lit_room()
    actor = make_pc(name="Actsexactor", room_vnum=room_vnum)
    victim = make_pc(name="Actsexvictim", room_vnum=room_vnum)
    viewer = make_pc(name="Actsexview", room_vnum=room_vnum)
    actor.sex = sex
    victim.sex = sex
    try:
        viewer.captured.clear()

        handler_game.act("$e $m $s / $E $M $S", actor, None, victim, merc.TO_NOTVICT)

        first = pronouns[:1].upper() + pronouns[1:]  # stock UPPER(buf[0])
        assert _heard(viewer) == ["%s / %s\n" % (first, pronouns)]
        assert discord.drain() == []
    finally:
        for ch in (actor, victim, viewer):
            _gone(ch)
