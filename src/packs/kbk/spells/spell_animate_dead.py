"""KBK's animate dead spell: a necromancer turns a corpse into a zombie that follows them."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    flags,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    hooks,
    instance,
    merc,
    object_creator,
    state_checks,
)

if TYPE_CHECKING:
    from rom24.handler_room import Room

ZOMBIE = 2901
# How much of a necromancer's power each undead takes: a zombie, a skeleton, a mummy.
CONTROL = {ZOMBIE: 6, 2921: 4, 2922: 12}


def _may_control(level: int) -> int:
    """KBK lets one go on while the sum, and 4 for the next, is not past this."""
    return next((most for below, most in ((30, 12), (35, 18), (40, 24), (52, 30)) if level < below), 35)


@api.spell(
    "animate dead",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=570,
    min_mana=100,
    beats=0,
    noun_damage="",
    msg_off="Your power to raise dead returns.",
    msg_obj="",
)
def spell_animate_dead(ctx: api.SpellCtx) -> None:
    """KBK necro.c 965-1105."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    if state_checks.is_affected(ch, sn) and level < 70:
        ch.send("You have not yet regained your powers over the dead.\n")
        return
    undead = (mob for mob in instance.npcs.values() if mob.master == ch.instance_id)
    if sum(CONTROL.get(mob.vnum, 0) for mob in undead) + 4 > _may_control(ch.level):
        ch.send("You already control as many undead as you can.\n")
        return
    # KBK: level 72 is a mob's, and it takes the corpse at hand.
    name = "corpse" if level == 72 else handler_magic.target_name
    if not name:
        ch.send("Animate which corpse?\n")
        return
    corpse = ch.get_item_here(name)
    if corpse is None or corpse.item_type not in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
        ch.send("You can't animate that.\n")
        return
    if corpse.extra_flags & flags.names(api.ExtraFlag)["corpse_no_animate"]:
        ch.send("That corpse can not sustain further life beyond the grave.\n")
        return
    if hooks.refused(ch, "sacrifice", corpse):  # what it holds is about to lie on the floor
        return

    for item_id in corpse.inventory[:]:
        item = instance.items[item_id]
        corpse.get(item)
        room.put(item)
    if level < 70:
        ch.affect_add(handler.init_affect(sn, level, 12, msg="unable to attempt animating the dead"))
    chance = ch.get_skill(sn)
    if ch.level < corpse.level:
        chance -= 3 * (corpse.level - ch.level)
    if game_utils.number_percent() > max(20, min(chance, 90)):
        handler_game.act("You fail and destroy $p", ch, corpse, None, merc.TO_CHAR)
        handler_game.act("$n tries to animate a corpse but destroys it.", ch, None, None, merc.TO_ROOM)
        corpse.extract()
        return
    handler_game.act(
        "$n utters an incantation and a burning red glow flares into the eyes of $p.", ch, corpse, None, merc.TO_ROOM
    )
    handler_game.act("$p shudders and comes to life!", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("You call upon the powers of the dark to give life to $p.", ch, corpse, None, merc.TO_CHAR)

    zombie = object_creator.create_mobile(instance.npc_templates[ZOMBIE])
    zombie.level = game_utils.c_umax(1, lambda: corpse.level - game_utils.number_range(3, 6))
    zombie.hit = zombie.max_hit = game_utils.dice(zombie.level, 15) + zombie.level * 20
    zombie.damroll += zombie.level * 7 // 10
    zombie.alignment = -1000
    whose = corpse.short_descr.split(maxsplit=3)[-1]  # "the corpse of" and whose it is
    zombie.short_descr = "the zombie of %s" % whose
    zombie.long_descr = "A zombie of %s is standing here.\n" % whose
    corpse.extract()
    room.put(zombie)
    zombie.affected_by |= api.AffectFlag.CHARM
    handler_ch.add_follower(zombie, ch)
    zombie.leader = ch.instance_id
