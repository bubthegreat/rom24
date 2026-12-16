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

Rolls are pinned via monkeypatch (helpers.pin_range) so these tests don't
depend on the seed: the "is this immune/no-op" roll (``number_range(0, 4)``)
is pinned away from 0, and the "does it hit" roll (``number_percent()``,
which pin_range pins as ``roll(1, 100)``) is pinned to 1, which always
clears the stock chance clamp (minimum 5).
"""
from helpers import _room, make_pc, pin_range, spawn_item

from rom24 import effects, handler_magic, instance, merc
from rom24.flags import AffectFlag


def _pin_rolls(monkeypatch):
    """Pin effects.py's two rolls (number_range(0, 4) and
    number_percent(), pinned as (1, 100)) to deterministic values."""

    def fake_range(a, b):
        if (a, b) == (0, 4):
            return 1  # never the 1-in-5 "no effect at all" roll
        if (a, b) == (1, 100):
            return 1  # always beats the stock chance clamp (min 5)
        return a

    pin_range(monkeypatch, fake_range)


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


# --- Fix round 1: remaining float/int-division and switch-translation bugs ---
#
# Stock does every one of these computations with C integer division
# (truncating toward zero). The port used Python's `/` (true division) in a
# few spots, which either raises (a float can't be a random.randint bound),
# or silently drifts the result away from the integer stock computes and
# leaves state (an item's AC-affect-free "destroy" chance, a pc's hunger/
# thirst condition) as a float instead of an int.


def test_fire_effect_on_character_does_not_crash_at_non_multiple_of_ten_level(
    monkeypatch, booted_world
):
    """fire_effect's TARGET_CHAR branch rolled a blind-affect duration from
    random.randint(0, level / 10). That raises TypeError whenever level
    isn't a multiple of 10, because random.randint requires integer bounds.
    Stock's number_range(0, level/10) truncates with C integer division;
    the fix is `level // 10`.

    Pin the save (not the roll) so the vulnerable branch is guaranteed to
    run. The stock-shaped number_range (wave 4 Task 7) no longer raises on
    a float bound, so every bound the rolls get is recorded and must be an
    int, as C's int parameters are.
    """
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    real_range = effects.game_utils.number_range
    bounds = []

    def recording(a, b):
        bounds.append((a, b))
        return real_range(a, b)

    monkeypatch.setattr(effects.game_utils, "number_range", recording)
    victim = make_pc(name="Scorchvictim", room_vnum=3001)

    effects.fire_effect(victim, 25, 50, merc.TARGET_CHAR)  # must not raise

    assert victim.is_affected(AffectFlag.BLIND), "the blind affect never landed"
    assert (0, 2) in bounds
    assert all(type(a) is int and type(b) is int for a, b in bounds), bounds


def test_poison_effect_poisons_food(monkeypatch, booted_world):
    """ITEM_FOOD must fall through into the poisoning logic like stock's
    switch (default: return; case ITEM_FOOD: break; ...). The port's
    mistranslated if/else attached the switch's "default: return" to the
    ITEM_DRINK_CON check instead, so food always returned early and could
    never be poisoned."""
    _pin_rolls(monkeypatch)
    room = _room(3001)
    food = spawn_item(6644, room)  # "a juicy steak"
    assert food.value[3] == 0, "fixture already poisoned; pick another vnum"

    effects.poison_effect(food, 20, 50, merc.TARGET_ITEM)

    assert food.value[3] == 1, "food was never poisoned"


def test_acid_chance_uses_stock_integer_division(monkeypatch, booted_world):
    """acid_effect's object-destroy chance was computed with float division
    (level / 4 + dam / 10); stock truncates each term first, like the
    sibling effects already do (level // 4 + dam // 10).

    level=23, dam=19 is chosen so the two computations diverge: float gives
    23/4 + 19/10 = 7.65 (then +10 for a scroll = 17.65, clamped), while
    stock's int math gives 23//4 + 19//10 = 6 (then +10 = 16). Pinning the
    "does it hit" roll to 17 lands strictly between the two: stock's integer
    chance (16) must fail the roll (item survives), while the old float
    chance (17.65) would have passed it (item destroyed).
    """

    def fake_range(a, b):
        if (a, b) == (0, 4):
            return 1  # never the 1-in-5 "no effect at all" roll
        if (a, b) == (1, 100):
            return 17  # strictly between the int (16) and float (19.65) chance
        return a

    pin_range(monkeypatch, fake_range)
    room = _room(3001)
    scroll = spawn_item(1362, room)  # "an old scroll", level 0, no special flags
    scroll_id = scroll.instance_id

    effects.acid_effect(scroll, 23, 19, merc.TARGET_ITEM)

    assert scroll_id in instance.items, (
        "acid used float division: a roll that stock's integer chance fails "
        "destroyed the scroll anyway"
    )


def test_cold_effect_gain_condition_uses_int_division(monkeypatch, booted_world):
    """cold_effect's hunger-condition bump was `dam / 20` (float). Stock's
    `dam/20` is C integer division: below 20 damage it truncates to 0, which
    gain_condition then treats as a no-op (its `value == 0` early-out), and
    at or above 20 it must add a plain int, not a float, to ch.condition."""
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: True)
    victim = make_pc(name="Frostbite", room_vnum=3001)
    victim.condition[merc.COND_HUNGER] = 10

    effects.cold_effect(victim, 20, 19, merc.TARGET_CHAR)  # 19 // 20 == 0

    assert victim.condition[merc.COND_HUNGER] == 10, "low damage must be a no-op"
    assert isinstance(victim.condition[merc.COND_HUNGER], int)

    effects.cold_effect(victim, 20, 45, merc.TARGET_CHAR)  # 45 // 20 == 2

    assert victim.condition[merc.COND_HUNGER] == 12, "must add stock's int amount (2)"
    assert isinstance(victim.condition[merc.COND_HUNGER], int)


def test_fire_effect_gain_condition_uses_int_division(monkeypatch, booted_world):
    """Same bug as above, in fire_effect's thirst-condition bump
    (`dam / 20`, should be `dam // 20`)."""
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: True)
    victim = make_pc(name="Heatstroke", room_vnum=3001)
    victim.condition[merc.COND_THIRST] = 10

    effects.fire_effect(victim, 20, 19, merc.TARGET_CHAR)  # 19 // 20 == 0

    assert victim.condition[merc.COND_THIRST] == 10, "low damage must be a no-op"
    assert isinstance(victim.condition[merc.COND_THIRST], int)

    effects.fire_effect(victim, 20, 45, merc.TARGET_CHAR)  # 45 // 20 == 2

    assert victim.condition[merc.COND_THIRST] == 12, "must add stock's int amount (2)"
    assert isinstance(victim.condition[merc.COND_THIRST], int)


def test_fire_effect_container_recursion_uses_int_division(monkeypatch, booted_world):
    """Task 8 carry-in B: fire_effect's TARGET_ITEM dump-contents branch
    recursed with ``level / 2, dam / 2`` (float division). Stock passes
    plain truncated ints (``level/2, dam/2`` in C), so the recursive call's
    level/dam must be ints, and must equal the truncated (not rounded)
    halves -- not Python floats."""
    _pin_rolls(monkeypatch)
    room = _room(3001)
    bag = spawn_item(3032, room)  # a container (ITEM_CONTAINER)
    spawn_item(614, bag)  # trash, nested inside the bag

    calls = []
    original = effects.fire_effect

    def spy(vo, level, dam, target):
        calls.append((vo, level, dam, target))
        return original(vo, level, dam, target)

    monkeypatch.setattr(effects, "fire_effect", spy)

    effects.fire_effect(bag, 21, 101, merc.TARGET_ITEM)

    assert len(calls) == 2, "expected the outer call plus one recursive call"
    _, rec_level, rec_dam, rec_target = calls[1]
    assert (rec_level, rec_dam) == (10, 50), "must be the C-truncated halves"
    assert isinstance(rec_level, int) and isinstance(rec_dam, int), (
        "must not be Python floats (10.5 would never equal the int 10 in "
        "later comparisons the way a float contaminates every downstream "
        "use of these values)"
    )
    assert rec_target == merc.TARGET_ITEM
