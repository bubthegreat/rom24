"""Wave 1 final-review fixes: cross-task gaps found by the whole-branch review.

Each test pins one finding from the final review brief against stock ROM
2.4b6.

Stock references: handler.c affect_remove_obj / affect_to_obj.
"""
import pytest

from helpers import make_pc, run, spawn_item
from rom24 import const, instance, merc, update

SWORD = merc.OBJ_VNUM_SCHOOL_SWORD


# --- C1: an expiring affect on a worn item --------------------------------------


def test_expiring_affect_on_a_worn_item_leaves_item_and_wearer(
    booted_world, monkeypatch, discord
):
    """Stock affect_remove_obj takes a worn object's affect off its carrier.

    The port indexed instance.characters with the wearer object itself, so
    item_update raised KeyError every tick for a blessed, wielded weapon.
    """
    pc = make_pc(name="Finalblesser", level=30, room_vnum=3001)
    sword = spawn_item(SWORD, pc)
    const.skill_table["bless"].spell_fun("bless", 30, pc, sword, merc.TARGET_ITEM)
    assert sword.flags.bless
    saves = pc.saving_throw
    run(pc, "wield sword")
    assert sword.equipped_to == "main_hand"
    assert pc.saving_throw == saves - 1  # equip_char applies the bless affect
    for paf in sword.affected:
        paf.duration = 0
    monkeypatch.setattr(instance, "items", {sword.instance_id: sword})
    start = len(pc.captured)

    update.item_update()

    assert discord.drain() == []
    assert sword.affected == []
    assert not sword.flags.bless
    assert pc.saving_throw == saves  # the wearer's modifier is gone too
    assert "holy aura fades" in "".join(pc.captured[start:])
