"""KBK magic.c spells, second half: the ones stock also has (spells/spells_magicB_c.py)."""

from rom24 import const, handler_game, merc
from rom24.flags import AffectFlag


def cast_on(name, ch, target, level=None, kind=merc.TARGET_CHAR):
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, kind)


def test_fly_is_kbks_and_a_bolo_stops_it(players, said):
    assert const.SPELLS.source("fly").startswith("kbk/spells/")
    ch = players("Mbflyer", guild="healer")
    cast_on("fly", ch, ch)
    assert ch.is_affected(AffectFlag.FLYING) and "Your feet rise off the ground." in said(ch)
    paf = ch.affected[-1]
    assert (paf.duration, paf.packs["kbk"].affect_list_msg, paf.packs["kbk"].aftype) == (53, "grants flight", 4)
    cast_on("fly", ch, ch)
    assert "You are already airborne." in said(ch)
    other = players("Mbbolo", guild="channeler")
    other.affect_add(handler_game.AFFECT_DATA(type="bolo toss", duration=2))
    cast_on("fly", other, other)
    assert not other.is_affected(AffectFlag.FLYING)
    assert "Your magic cannot overcome the weight of the bolo" in said(other)

