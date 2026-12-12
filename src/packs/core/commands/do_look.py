from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import game_utils
from rom24 import handler_ch
from rom24 import handler_game
from rom24 import interp
from rom24 import api
from rom24 import const
from rom24 import instance
from rom24 import settings
from rom24.miniboa import terminal
from rom24.flags import CommFlag, ContainerFlag, ExitFlag, PlrFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living


def _show_container(ch: Living, item: Items) -> bool:
    """Show a container/corpse/drink's contents or fill level.

    Returns True if ``item`` was such a type (and its contents were shown),
    False otherwise. Shared by 'look in <x>' and a bare 'look <x>' so a bare
    look at a container defaults to look-in behavior.
    """
    item_type = item.item_type
    if item_type == merc.ITEM_DRINK_CON:
        if cast("int", item.value[1]) <= 0:  # a drink container (item type tested above): value[1] is its amount, a number
            ch.send("It is empty.\n")
            return True
        if cast("int", item.value[1]) < game_utils.c_div(cast("int", item.value[0]), 4):  # a drink container (item type tested above): value[1] is its amount, value[0] its capacity, numbers
            amnt = "less than half-"
        elif cast("int", item.value[1]) < game_utils.c_div(3 * cast("int", item.value[0]), 4):  # a drink container (item type tested above): value[1] is its amount, value[0] its capacity, numbers
            amnt = "about half-"
        else:
            amnt = "more than half-"
        # Stock act_info.c 1084: "filled with  a" has two spaces.
        ch.send(
            "It's %sfilled with  a %s liquid.\n"
            % (amnt, const.liq_table[cast("str", item.value[2])].color)  # a drink container (item type tested above): value[2] is its liquid's name
        )
        return True
    if (
        item_type == merc.ITEM_CONTAINER
        or item_type == merc.ITEM_CORPSE_NPC
        or item_type == merc.ITEM_CORPSE_PC
    ):
        if cast("int", item.value[1]) & ContainerFlag.CLOSED:  # a container or a corpse (item types tested above): value[1] is its flags, a number
            ch.send("It is closed.\n")
            return True
        handler_game.act("$p holds:", ch, item, None, merc.TO_CHAR)
        handler_ch.show_list_to_char(item.inventory, ch, True, True)
        return True
    return False


_DIRECTIONS = {
    "n": 0, "north": 0, "e": 1, "east": 1, "s": 2, "south": 2,
    "w": 3, "west": 3, "u": 4, "up": 4, "d": 5, "down": 5,
}


def do_look(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # Stock 993 returns only when there is no descriptor; a switched
    # immortal's mob looks like anyone else.
    if not ch.desc:
        return
    if ch.position < merc.POS_SLEEPING:
        ch.send("You can't see anything but stars!\n")
        return
    if ch.position == merc.POS_SLEEPING:
        ch.send("You can't see anything, you're sleeping!\n")
        return
    if not ch.check_blind():
        return
    room = ch.in_room
    if (
        not ch.is_npc()
        and not ch.act & PlrFlag.HOLYLIGHT
        and ch.in_room.is_dark()  # ty: ignore[missing-union-attribute] a looker in no room raises AttributeError here, as before: stock do_look (act_info.c 1013) hands room_is_dark the NULL in_room, which it dereferences (handler.c 2356)
    ):
        ch.send("It is pitch black ... \n")
        handler_ch.show_char_to_char(cast("Room", room).people, ch)  # Room: room is ch.in_room, whose is_dark() the test above called (it raises AttributeError for None)
        return
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    number, arg3 = game_utils.number_argument(arg1)
    count = 0
    if not arg1 or arg1 == "auto":
        # 'look' or 'look auto'
        ch.send(room.name)  # ty: ignore[missing-union-attribute] a looker in no room raises AttributeError here, as before: stock do_look (act_info.c 1028) reads the NULL in_room's name
        # Stock 1030-1034: " [Room %d]" for an immortal NPC or holylight.
        if ch.is_immortal() and (ch.is_npc() or ch.act & PlrFlag.HOLYLIGHT):
            ch.send(" [[Room %d]]" % cast("Room", room).vnum)  # Room: room is ch.in_room, whose name the send above read (it raises AttributeError for None)
        # Port-only immortal omni mode: the room's instance id. PLR_OMNI
        # is ACT_GAIN's bit, so read it only on a player, as stock reads
        # every PLR_ bit (`!IS_NPC(ch) && IS_SET(ch->act, ...)`).
        if not ch.is_npc() and ch.act & PlrFlag.OMNI:
            ch.send(" Room[[{room.instance_id}]]".format(room=room))
        ch.send("\n")
        # Stock 1038-1043: "  " and the description, which ends in its own
        # newline (db.c fread_string keeps it).
        if not arg1 or (not ch.is_npc() and not ch.comm & CommFlag.BRIEF):
            ch.send("  " + cast("Room", room).description)  # Room: room is ch.in_room, whose name the send above read (it raises AttributeError for None)
        if not ch.is_npc() and ch.act & PlrFlag.AUTOEXIT:
            ch.send("\n")
            ch.do_exits("auto")
        handler_ch.show_list_to_char(cast("Room", room).items, ch, False, False)  # Room: room is ch.in_room, whose name the send above read (it raises AttributeError for None)
        handler_ch.show_char_to_char(cast("Room", room).people, ch)  # Room: room is ch.in_room, whose name the send above read (it raises AttributeError for None)
        return
    if arg1 == "i" or arg1 == "in" or arg1 == "on":
        # 'look in'
        if not arg2:
            ch.send("Look in what?\n")
            return
        item = ch.get_item_here(arg2)
        if not item:
            ch.send("You do not see that here.\n")
            return
        if not _show_container(ch, item):
            ch.send("That is not a container.\n")
        return
    victim = ch.get_char_room(arg1)
    if victim:
        handler_ch.show_char_to_char_1(victim, ch)
        return
    # Port extra, off by default (wave-4 backlog item 6): a bare
    # 'look <container/corpse>' defaults to look-in and shows its contents.
    # Stock act_info.c 1111-1198 has no such default; a bare look falls
    # through to the extra-description/name match below, which shows the
    # item's own long description instead.
    if settings.LOOK_CONTAINER_SHOWS_CONTENTS:
        citem = ch.get_item_here(arg1)
        if citem and citem.item_type in (
            merc.ITEM_CONTAINER,
            merc.ITEM_CORPSE_NPC,
            merc.ITEM_CORPSE_PC,
            merc.ITEM_DRINK_CON,
        ):
            _show_container(ch, citem)
            return
    # Stock 1117-1177: the object's own extra descriptions, then its index's.
    # The carried loop moves on after one that is not the one asked for; the
    # room loop does not (stock has no `else continue` there), so the next
    # list, and then the name, can count again.
    for obj_list, carried in ((ch.items, True), (cast("Room", room).items, False)):  # Room: room is ch.in_room, whose people get_char_room above walked (it raises AttributeError for None; "self" returned above)
        for obj_id in obj_list:
            item = instance.items[obj_id]
            if not ch.can_see_item(item):
                continue
            index = instance.item_templates.get(item.vnum)
            passed = False
            # `string obj ... ed` and `string obj ... long` set these texts;
            # stock sends them as they are (1125-1172), so they go out as
            # typed. Stock tests `pdesc != NULL`: an empty text still
            # matches (sewer.are object 7209 has one).
            for texts in (item.extra_descr, index.extra_descr if index is not None else []):
                pdesc = game_utils.get_extra_descr(arg3, texts)
                if pdesc is None:
                    continue
                count += 1
                if count == number:
                    ch.send(terminal.as_typed(pdesc))
                    return
                if carried:
                    passed = True
                    break
            if passed:
                continue
            if game_utils.is_name(arg3, item.name.lower()):
                count += 1
                if count == number:
                    ch.send("%s\n" % terminal.as_typed(item.description))
                    return
    pdesc = game_utils.get_extra_descr(arg3, cast("Room", room).extra_descr)  # Room: room is ch.in_room, whose people get_char_room above walked (it raises AttributeError for None; "self" returned above)
    if pdesc is not None:  # stock act_info.c 1180
        count += 1
        if count == number:
            ch.send(pdesc)
            return
    if count > 0 and count != number:
        if count == 1:
            # Stock 1192: the word the player typed, as typed.
            ch.send("You only see one %s here.\n" % terminal.as_typed(arg3))
        else:
            ch.send("You only see %d of those here.\n" % count)
        return
    # Stock 1200-1210: only the exact words "n"/"north" and so on.
    door = _DIRECTIONS.get(arg1)
    if door is None:
        ch.send("You do not see that here.\n")
        return
    # 'look direction'
    pexit = cast("Room", room).exit[door]  # Room: room is ch.in_room, whose people get_char_room above walked (it raises AttributeError for None; "self" returned above)
    if not pexit:
        ch.send("Nothing special there.\n")
        return

    if pexit.description:
        ch.send(pexit.description)
    else:
        ch.send("Nothing special there.\n")
    # Stock 1224-1226: no door line when the keyword starts with a space.
    if pexit.keyword and pexit.keyword[0] != " ":
        if pexit.exit_info & ExitFlag.CLOSED:
            handler_game.act("The $d is closed.", ch, None, pexit.keyword, merc.TO_CHAR)
        elif pexit.exit_info & ExitFlag.ISDOOR:
            handler_game.act("The $d is open.", ch, None, pexit.keyword, merc.TO_CHAR)
    return


api.register("look", do_look, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("read", do_look, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
