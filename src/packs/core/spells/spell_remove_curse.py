from rom24 import api
from rom24 import const
from rom24 import handler_game
from rom24 import handler_magic
from rom24 import instance
from rom24 import merc


@api.spell(
    "remove curse",
    skill_level={"mage": 53, "cleric": 18, "thief": 53, "warrior": 22},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_OBJ_CHAR_DEF,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(35),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="!Remove Curse!",
    msg_obj="",
)
def spell_remove_curse(ctx):
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    found = False
    # do object cases first */
    if target == merc.TARGET_ITEM:
        obj = victim

        if obj.flags.no_drop or obj.flags.no_remove:
            if not obj.flags.no_uncurse and not handler_magic.saves_dispel(
                level + 2, obj.level, 0
            ):
                obj.flags.no_drop = False
                obj.flags.no_remove = False
                handler_game.act("$p glows blue.", ch, obj, None, merc.TO_ALL)
                return
            handler_game.act(
                "The curse on $p is beyond your power.", ch, obj, None, merc.TO_CHAR
            )
            return

        handler_game.act(
            "There doesn't seem to be a curse on $p.", ch, obj, None, merc.TO_CHAR
        )
        return

    # characters */
    if handler_magic.check_dispel(level, victim, "curse"):
        victim.send("You feel better.\n")
        handler_game.act("$n looks more relaxed.", victim, None, None, merc.TO_ROOM)

    # Stock iterates victim->carrying; under this port's Task 20 equipment
    # model, a worn item lives in victim.inventory too, so victim.items (the
    # still-resolvable ids in it) is the equivalent full carrying list.
    for item_id in victim.items:
        obj = instance.items[item_id]
        if (obj.flags.no_drop or obj.flags.no_remove) and not obj.flags.no_uncurse:
            # attempt to remove curse */
            if not handler_magic.saves_dispel(level, obj.level, 0):
                obj.flags.no_drop = False
                obj.flags.no_remove = False
                handler_game.act("Your $p glows blue.", victim, obj, None, merc.TO_CHAR)
                handler_game.act("$n's $p glows blue.", victim, obj, None, merc.TO_ROOM)
                break
