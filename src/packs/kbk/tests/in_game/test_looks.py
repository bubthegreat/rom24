"""How KBK shows things and people (hooks/looks.py): its marks, its lines and
its words, in stock's own commands too."""
from helpers import pin_range, run, spawn_item

from rom24 import api, handler_game, merc
from rom24.flags import CommFlag

PLATE = 3046


def cloak(ch):
    """What the command `cloak` does when it succeeds (KBK act_move.c 3419-3452)."""
    api.pack_module("kbk/lib/state.py").cloak(ch)


def affect(ch, name):
    ch.affect_add(handler_game.AFFECT_DATA(type=name, level=50, duration=5))


# --- the cloak: KBK's gsn_cloak_form is the skill "cloak" (const.c 9080-9086) ----------


def test_a_cloaked_one_in_the_room(players):
    """KBK act_info.c 380-396: no title, and its own name to a god and to
    an Ancient; pers 5011: "a cloaked figure"."""
    ch, god, other = players("Lkcloaker"), players("Lkgod", level=60), players("Lkmortal")
    ch.title = "the Tall"
    cloak(ch)
    assert "A cloaked figure is here.\n" in run(other, "look") and "Lkcloaker" not in run(other, "look")
    assert "[[Lkcloaker]] A cloaked figure is here.\n" in run(god, "look")


def test_a_look_at_a_cloaked_one_shows_only_the_cloak(players, monkeypatch):
    """KBK act_info.c showDesc 4303, showEq 4357, showInventory 4386, and
    do_glance 1390."""
    ch, other = players("Lkhooded"), players("Lklooker")
    other.learned["peek"] = 100
    plate = spawn_item(PLATE, ch)
    ch.equip(plate, True, False)
    ch.description = "A tall man.\n"
    pin_range(monkeypatch, lambda low, high: 1)
    cloak(ch)
    ch.hit = ch.max_hit
    assert run(other, "look figure") == (
        "The figure is buried deep within a dark colored cloak.\nA cloaked figure is in excellent condition.\n"
    )
    assert run(other, "glance figure") == "The figure is buried deep within a dark colored cloak.\n"
    plate.extract()


def test_a_cloaked_ones_corpse_in_an_area_for_exploring_is_still_its_own(players, monkeypatch):
    """KBK update.c obj_update 1612-1613."""
    lib = api.pack_module("kbk/lib/sys_update.py")
    ch = players("Lkcorpse")
    corpse = spawn_item(merc.OBJ_VNUM_CORPSE_PC, ch.in_room)
    plate = spawn_item(PLATE, corpse)
    corpse.owner = "Lkcorpse"
    monkeypatch.setattr(ch.in_room.in_area.packs["kbk"], "explore", True)
    cloak(ch)
    assert lib._pc_corpse(corpse)
    assert plate.in_living is ch
    plate.extract()


# --- marks ----------------------------------------------------------------------------


def test_an_immortal_sees_through_a_disguise(players):
    """KBK act_info.c 398-404."""
    ch, god, other = players("Lkdisg"), players("Lkgodd", level=60), players("Lkmortd")
    ch.title = "the Tall"
    affect(ch, "disguise")
    ch.true_name, ch.name = ch.name, "Somebody"
    assert "Somebody (Lkdisg in disguise) is here.\n" in run(god, "look")
    assert "Somebody is here.\n" in run(other, "look")
    ch.name = "Lkdisg"
    ch.comm &= ~CommFlag.BRIEF
