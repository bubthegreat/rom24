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


def test_stocks_lists_have_kbks_marks(players):
    """KBK act_info.c format_obj_to_char 125-160, showEq 4374, show_list_to_char
    190-210, and where_name's "worn on body" (49)."""
    from rom24.flags import ExtraFlag, PlrFlag

    ch, imm = players("Lkbearer"), players("Lkseer", level=60)
    plate, hidden = spawn_item(PLATE, ch), spawn_item(PLATE, ch.in_room)
    plate.affected.append(handler_game.AFFECT_DATA(type="unholy bless", level=1, duration=5))
    ch.raw_equip(plate, "about_body")
    assert run(ch, "equipment") == "You are using:\n<worn on body>      (Unholy Blessing) a bronze breast plate\n"
    imm.act |= PlrFlag.HOLYLIGHT
    assert "<worn on body>      (Unholy Blessing) a bronze breast plate  [[ 3046]]\n" in run(imm, "look lkbearer")
    hidden.extra_flags |= ExtraFlag(1 << 28)
    assert hidden.description not in run(ch, "look")
    assert "     (Hidden) %s  [[ 3046]]\n" % hidden.description in run(imm, "look")
    for item in (plate, hidden):
        item.extract()


def test_an_immortal_one_cannot_see_is_an_immortal(players):
    """KBK act_info.c pers 5017: act()'s $n too."""
    god, ch = players("Lkwizi", level=60), players("Lkplain")
    god.invis_level = 60
    assert "An Immortal says 'boo'\n" in (run(god, "say boo"), "".join(ch.captured))[1]


def test_a_globe_of_darkness(players, monkeypatch):
    """KBK act_info.c 685-716 and 1488-1508."""
    from rom24.flags import AffectFlag

    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    ch, imm, seer = players("Lkglobed"), players("Lkglobgod", level=60), players("Lkredeyes")
    monkeypatch.setattr(raffects, "room_affected", lambda room, sn: sn == "globe of darkness")
    seer.affected_by |= AffectFlag.INFRARED
    assert run(ch, "look") == "It is pitch black ... \nYou see glowing red eyes watching YOU!\n"
    text = run(imm, "look")
    assert (
        text.startswith(ch.in_room.name)
        and text.endswith("You see glowing red eyes watching YOU!\n")
        and "Lkglobed" not in text
    )
