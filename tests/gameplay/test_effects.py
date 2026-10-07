"""acid_effect (and sibling effects) parity.

Stock reference: effects.c acid_effect, cold_effect, fire_effect,
poison_effect, shock_effect.

Two bugs in the port's acid_effect:

1. A non-container item that fails nothing (i.e. should be destroyed) was
   never extracted, because ``item.extract()`` sat inside
   ``if item.inventory:``. Stock always calls ``extract_obj`` after the
   (possibly empty) dump-contents loop.
2. The armor-etch branch corrupted the wearer's ``armor`` list (assigning a
   list into a single index) and only returned early when the armor was
   worn, so unworn armor fell through into the destroy-the-object path.
   Stock always returns after etching, worn or not, and only ever adds 1 to
   each of the wearer's four armor slots (``ch->armor[i] += 1``) when the
   item is actually worn.

Rolls are pinned via monkeypatch so these tests don't depend on random.randint:
the "is this immune/no-op" roll (``randint(0, 4)``) is pinned away from 0, and
the "does it hit" roll (``randint(1, 100)``) is pinned to 1, which always
clears the stock chance clamp (minimum 5).
"""
from helpers import _room, make_pc, spawn_item
from rom24 import effects, instance, merc


def _pin_rolls(monkeypatch):
    """Pin effects.py's two random.randint call sites to deterministic values."""

    def fake_randint(a, b):
        if (a, b) == (0, 4):
            return 1  # never the 1-in-5 "no effect at all" roll
        if (a, b) == (1, 100):
            return 1  # always beats the stock chance clamp (min 5)
        return a

    monkeypatch.setattr(effects.random, "randint", fake_randint)


def test_acid_destroys_floor_scroll(monkeypatch, booted_world):
    """A scroll on the floor, hit by acid and failing the roll check above,
    is extracted from the world (bug 1: extract() was gated on contents)."""
    _pin_rolls(monkeypatch)
    room = _room(3001)
    scroll = spawn_item(7703, room)
    scroll_id = scroll.instance_id

    effects.acid_effect(scroll, 20, 50, merc.TARGET_ITEM)

    assert scroll_id not in instance.items, "acid-hit scroll was not extracted"
    assert scroll_id not in room.items


def test_acid_etches_worn_armor_without_corrupting_it(monkeypatch, booted_world):
    """Worn armor etched by acid: the wearer's armor list gains +1 in all
    four slots (stock's ch->armor[i] += 1), and stays a list of 4 ints
    (bug 2: the port assigned a list into armor[i])."""
    _pin_rolls(monkeypatch)
    pc = make_pc(name="Etchvictim", room_vnum=3001)
    vest = spawn_item(3703, pc)
    pc.equip(vest)
    before = list(pc.armor)

    effects.acid_effect(vest, 20, 50, merc.TARGET_ITEM)

    assert pc.armor == [a + 1 for a in before]
    assert len(pc.armor) == 4
    assert all(isinstance(a, int) for a in pc.armor), "armor must stay a list of 4 ints"
    assert vest.instance_id in instance.items, "etched armor must not be destroyed"
    ac_affects = [af for af in vest.affected if af.location == merc.APPLY_AC]
    assert len(ac_affects) == 1
    assert ac_affects[0].modifier == 1


def test_acid_etches_unworn_armor_instead_of_destroying_it(monkeypatch, booted_world):
    """Unworn armor (on the floor) is also only ever etched, never destroyed
    (bug 2's second half: stock always returns after the armor branch,
    worn or not)."""
    _pin_rolls(monkeypatch)
    room = _room(3001)
    vest = spawn_item(3703, room)

    effects.acid_effect(vest, 20, 50, merc.TARGET_ITEM)

    assert vest.instance_id in instance.items, "unworn armor must not be destroyed by acid"
    ac_affects = [af for af in vest.affected if af.location == merc.APPLY_AC]
    assert len(ac_affects) == 1
    assert ac_affects[0].modifier == 1


def test_fire_destroys_container_and_spills_contents(monkeypatch, booted_world):
    """A container destroyed by fire dumps its contents into the room first,
    as stock does, rather than losing them."""
    _pin_rolls(monkeypatch)
    room = _room(3001)
    bag = spawn_item(3032, room)
    bottle = spawn_item(3001, bag)
    bag_id = bag.instance_id
    bottle_id = bottle.instance_id

    effects.fire_effect(bag, 20, 50, merc.TARGET_ITEM)

    assert bag_id not in instance.items, "burning container was not extracted"
    assert bottle_id in instance.items, "spilled contents must survive"
    assert bottle_id in room.items, "spilled contents must land in the room"
