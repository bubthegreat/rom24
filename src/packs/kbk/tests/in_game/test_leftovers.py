"""The last leftovers of the port: KBK's lines for the flags of a worn
thing (handler.c equip_char, unequip_char), a reset's zap by KBK's rule,
KBK's words to the immortals at a login and a reconnect, and the order of a
login (comm.c nanny)."""

from helpers import _room, run, spawn_item, spawn_mob

from rom24 import api, handler_game, instance, merc
from rom24.flags import AffectFlag, ImmFlag

SWORD, VAGABOND, TEMPLE = 3022, 3063, 3001


def _paf(where, bit, location=merc.APPLY_NONE, modifier=0):
    return handler_game.AFFECT_DATA(
        where=where, type=-1, level=20, duration=-1, location=location, modifier=modifier, bitvector=bit,
    )


def remainder():
    return api.pack_module("kbk/lib/remainder_helpers.py")


# --- equip_char's lines (handler.c 2219-2272, 2320-2391) ----------------------------------


def test_kbks_flag_names(booted_world):
    """KBK handler.c affect_bit_name and imm_bit_name: KBK's own names, its
    order, and "none" for a flag it leaves out."""
    names = remainder()
    assert names.affect_bit_name(AffectFlag.SANCTUARY | AffectFlag.DETECT_EVIL) == "detect_evil sanctuary"
    assert names.affect_bit_name(AffectFlag.PROTECT_EVIL | AffectFlag.DARK_VISION) == "prot_evil dark_vision"
    assert names.affect_bit_name(1 << 30) == "camouflage"
    assert names.affect_bit_name(AffectFlag.WEAKEN | AffectFlag.REGENERATION) == "none"
    assert names.imm_bit_name(ImmFlag.BASH | ImmFlag.PIERCE | ImmFlag.SLASH) == "blunt piercing slashing"
    assert names.imm_bit_name(ImmFlag.WOOD | ImmFlag.SILVER | ImmFlag.IRON) == "iron wood silver"
    assert names.imm_bit_name(ImmFlag.SOUND) == "none"


def test_wield_tells_the_flags_of_the_index_affects(players, monkeypatch):
    ch = players("Sanctified")
    ch.learned["sword"] = 90
    sword = spawn_item(SWORD, ch)
    template = instance.item_templates[SWORD]
    monkeypatch.setattr(template, "affected", [
        _paf(merc.TO_AFFECTS, AffectFlag.SANCTUARY), _paf(merc.TO_RESIST, ImmFlag.FIRE | ImmFlag.COLD),
    ])
    text = run(ch, "wield sword")
    name = sword.short_descr
    assert text == (
        "You wield %s.\nYou are now affected by sanctuary.\nYour body feels resistant to fire cold.\n"
        "You feel quite confident with %s.\n" % (name, name)
    )
    text = run(ch, "remove sword")
    assert "You are no longer affected by sanctuary.\nYou feel less resistant to fire cold.\n" in text


def test_own_affects_tell_only_with_a_location_and_a_modifier(players):
    """KBK handler.c 2249-2272: an object's own affect tells its flag only
    when it changes a location by something."""
    ch = players("Immunized")
    ch.learned["sword"] = 90
    sword = spawn_item(SWORD, ch)
    sword.affected.append(_paf(merc.TO_IMMUNE, ImmFlag.POISON, merc.APPLY_STR, 1))
    sword.affected.append(_paf(merc.TO_VULN, ImmFlag.HOLY))
    text = run(ch, "wield sword")
    assert "Your body builds an immunity to poison.\n" in text
    assert "vulnerable" not in text
    # KBK unequip_char 2358-2396 tells an own affect's end only when it is a
    # spell's (APPLY_SPELL_AFFECT): this one goes in silence.
    assert "immunity" not in run(ch, "remove sword")


def test_an_own_spell_affect_ends_once_for_each_affect_it_passes(players):
    """KBK handler.c unequip_char 2358-2386: the line of an object's own
    APPLY_SPELL_AFFECT is inside the loop over the wearer's affects; it is
    told for each one up to the one it takes off."""
    ch = players("Repeated")
    ch.learned["sword"] = 90
    sword = spawn_item(SWORD, ch)
    sword.affected.append(_paf(merc.TO_AFFECTS, AffectFlag.HASTE, merc.APPLY_SPELL_AFFECT, 1))
    assert "You are now affected by haste.\n" in run(ch, "wield sword")
    ch.affect_add(_paf(merc.TO_AFFECTS, 0, merc.APPLY_STR, 1))  # newer: it is passed first
    text = run(ch, "remove sword")
    assert text.count("You are no longer affected by haste.\n") == 2


# --- an E reset zaps by KBK's rule (handler.c equip_char 2170) -------------------------------


def test_a_reset_zaps_by_kbks_alignment(booted_world):
    """KBK's IS_GOOD is an alignment past 0: a mob of alignment 100 is good,
    and an anti-good thing a reset gives it zaps (stock: good from 350)."""
    from rom24 import db
    from rom24.flags import ExtraFlag
    from rom24.world_classes import Reset

    mob = spawn_mob(VAGABOND, _room(TEMPLE))
    try:
        mob.alignment = 100
        template = instance.item_templates[SWORD]
        reset = Reset()
        reset.command, reset.arg1, reset.arg2, reset.arg3 = "E", SWORD, -1, 16
        reset.slot = "main_hand"
        old = template.extra_flags
        template.extra_flags = old | ExtraFlag.ANTI_GOOD
        try:
            db.g_e_reset(reset, True, 10, mob)
        finally:
            template.extra_flags = old
        assert mob.get_eq("main_hand") is None
    finally:
        mob.extract(True)
