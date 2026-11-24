import logging


logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import comm
from rom24 import merc
from rom24 import interp
from rom24 import const
from rom24 import game_utils


def do_skills(ctx):
    ch = ctx.ch
    argument = ctx.arg
    fAll = False
    found = False
    min_lev = 1
    max_lev = merc.LEVEL_HERO
    level = 0
    skill = None
    if ch.is_npc():
        return
    argument = argument.lower()
    if argument:
        fAll = True

        if not "all".startswith(argument):
            # Stock is_number (a sign is allowed) and atoi.
            argument, arg = game_utils.read_word(argument)
            if not game_utils.is_number(arg):
                ch.send("Arguments must be numerical or all.\n")
                return

            max_lev = game_utils.atoi(arg)

            if max_lev < 1 or max_lev > merc.LEVEL_HERO:
                ch.send("Levels must be between 1 and %d.\n" % merc.LEVEL_HERO)
                return

            if argument:
                argument, arg = game_utils.read_word(argument)
                if not game_utils.is_number(arg):
                    ch.send("Arguments must be numerical or all.\n")
                    return

                min_lev = max_lev
                max_lev = game_utils.atoi(arg)

                if max_lev < 1 or max_lev > merc.LEVEL_HERO:
                    ch.send("Levels must be between 1 and %d.\n" % merc.LEVEL_HERO)
                    return

                if min_lev > max_lev:
                    ch.send("That would be silly.\n")
                    return

    skill_columns = {}
    skill_list = {}

    for sn, skill in const.skill_table.items():
        level = skill.skill_level[ch.guild.name]
        if (
            level < merc.LEVEL_HERO + 1
            and (fAll or level <= ch.level)
            and level >= min_lev
            and level <= max_lev
            and skill.spell_fun is None
            and ch.learned.get(sn, 0) > 0
        ):
            found = True
            level = skill.skill_level[ch.guild.name]
            if ch.level < level:
                buf = "%-18s n/a      " % skill.name
            else:
                buf = "%-18s %3d%%      " % (skill.name, ch.learned[sn])

            if level not in skill_list:
                skill_list[level] = "\nLevel %2d: %s" % (level, buf)
                skill_columns[level] = 0
            else:  # append
                skill_columns[level] += 1
                if skill_columns[level] % 2 == 0:
                    skill_list[level] += "\n          "
                skill_list[level] += buf

    # return results
    if not found:
        ch.send("No skills found.\n")
        return

    # Stock prints skill_list[0..LEVEL_HERO] in level order (skills.c 480-483).
    # Stock adds each level's line to a BUFFER, then "\n\r" (skills.c 483-488).
    output = game_utils.Buffer()
    for lev in sorted(skill_list):
        output.add(skill_list[lev])
    output.add("\n")
    comm.page_to_char(output.string, ch)


api.register("skills", do_skills, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
