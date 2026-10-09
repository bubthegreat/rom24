"""Wave 3, Task 3: small stock divergences (backlog items 6-14).

Each test cites the stock function it protects. Stock source lives under
.superpowers/ref/rom24b6/src/.
"""
from rom24 import const, handler_magic, instance, merc

from helpers import make_pc, spawn_mob, _room


def test_say_spell_npc_caster_matches_mage_pc(discord, booted_world):
    """magic.c say_spell (~line 199): act((!IS_NPC(rch) && ch->class==rch->class)
    ? buf : buf2, ...). buf is the real spell name; buf2 is the disguised
    incantation. An NPC's class field defaults to 0 (mage) in stock, so a
    switched NPC caster compares as class mage. A mage PC listener (class
    match, and not an NPC) hears the real name."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    caster = spawn_mob(3068, room)  # any mob template; NPC, no guild set
    mage_pc = make_pc(name="Mage1", guild="mage", room_vnum=merc.ROOM_VNUM_SCHOOL)
    warrior_pc = make_pc(name="War1", guild="warrior", room_vnum=merc.ROOM_VNUM_SCHOOL)

    spell = const.skill_table["fireball"]

    mage_pc.captured.clear()
    warrior_pc.captured.clear()
    handler_magic.say_spell(caster, spell)

    mage_text = "".join(mage_pc.captured)
    warrior_text = "".join(warrior_pc.captured)

    assert "fireball" in mage_text, mage_text
    assert "fireball" not in warrior_text, warrior_text
