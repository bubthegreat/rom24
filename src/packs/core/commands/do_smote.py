import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import instance


def do_smote(ctx):
    """Stock act_wiz.c do_smote (343-434), letter for letter."""
    ch = ctx.ch
    argument = ctx.arg
    # Stock sets `matches` once, here, and only the letter loop resets it:
    # a listener's pass starts with the count the last one ended with.
    matches = 0
    if not ch.is_npc() and ch.comm.is_set(merc.COMM_NOEMOTE):
        ch.send("You can't show your emotions.\n")
        return
    if not argument:
        ch.send("Emote what?\n")
        return
    if ch.name not in argument:
        ch.send("You must include your name in an smote.\n")
        return
    ch.send(argument + "\n")
    for vch_id in ch.in_room.people:
        vch = instance.characters[vch_id]
        if vch.desc is None or vch == ch:
            continue
        start = argument.find(vch.name)
        if start < 0:
            vch.send(argument + "\n")
            continue
        # temp is the text before the name; `name` walks vch->name.
        temp = argument[:start]
        last = ""
        name_len = len(vch.name)
        name = 0
        for letter in argument[start:]:
            if letter == "'" and matches == name_len:
                temp += "r"
                continue
            if letter == "s" and matches == name_len:
                matches = 0
                continue
            if matches == name_len:
                matches = 0
            # *letter == *name: past the end of the name, *name is '\0'.
            if name < name_len and letter == vch.name[name]:
                matches += 1
                name += 1
                if matches == name_len:
                    temp += "you"
                    last = ""
                    name = 0
                    continue
                last += letter
                continue
            matches = 0
            temp += last + letter
            last = ""
            name = 0
        vch.send(temp + "\n")
    return


api.register("smote", do_smote, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
