"""Task 18: act() formats the message separately for each recipient.

Stock comm.c act_new builds ``buf`` for each recipient from the untouched
``format``. It substitutes $n / $N with PERS(ch, to) and $p / $P with
can_see_obj(to, obj), so each viewer sees what that viewer can see. Then it
capitalizes the first letter of that recipient's text.

The port reassigned ``format`` inside the per-recipient loop. After the first
recipient, the $ codes were already gone, so everyone got the first viewer's
text.

Each test runs in both recipient orders: the viewer who can see goes first,
then the viewer who cannot see goes first.
"""
import pytest

from helpers import make_pc, spawn_item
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
