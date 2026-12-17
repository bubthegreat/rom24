"""Spell helpers (stock magic.c): the words a caster utters, saving throws, finding a spell, casting from objects."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import const, game_utils, handler_game, hooks, instance, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living

__author__ = "syn"

logger = logging.getLogger(__name__)

# Stock magic.c say_spell syl_table, in stock order (the first entry that
# prefixes the rest of the name wins).
_SYL_TABLE = (
    (" ", " "),
    ("ar", "abra"),
    ("au", "kada"),
    ("bless", "fido"),
    ("blind", "nose"),
    ("bur", "mosa"),
    ("cu", "judi"),
    ("de", "oculo"),
    ("en", "unso"),
    ("light", "dies"),
    ("lo", "hi"),
    ("mor", "zak"),
    ("move", "sido"),
    ("ness", "lacri"),
    ("ning", "illa"),
    ("per", "duda"),
    ("ra", "gru"),
    ("fresh", "ima"),
    ("re", "candus"),
    ("son", "sabru"),
    ("tect", "infra"),
    ("tri", "cula"),
    ("ven", "nofo"),
    ("a", "a"),
    ("b", "b"),
    ("c", "q"),
    ("d", "e"),
    ("e", "z"),
    ("f", "y"),
    ("g", "o"),
    ("h", "p"),
    ("i", "u"),
    ("j", "y"),
    ("k", "t"),
    ("l", "r"),
    ("m", "w"),
    ("n", "i"),
    ("o", "a"),
    ("p", "s"),
    ("q", "d"),
    ("r", "f"),
    ("s", "g"),
    ("t", "h"),
    ("u", "j"),
    ("v", "z"),
    ("w", "x"),
    ("x", "n"),
    ("y", "l"),
    ("z", "k"),
)


def _incantation(name: str) -> str:
    """Stock say_spell: walk the name left to right. At each point append
    the `new` of the first syl_table entry whose `old` prefixes the rest
    (str_prefix ignores case) and skip that `old`. A character no entry
    matches is skipped with nothing appended."""
    buf = ""
    pos = 0
    lowered = name.lower()
    while pos < len(name):
        for old, new in _SYL_TABLE:
            if lowered.startswith(old, pos):
                buf += new
                pos += len(old)
                break
        else:
            pos += 1
    return buf


# Magic functions
def say_spell(ch: Living, spell: const.skill_type) -> None:
    """Stock magic.c say_spell: ``ch`` utters the words of ``spell``. A listener of the caster's own class
    hears the spell's name, and the others hear the disguised words."""
    incantation = _incantation(spell.name)

    buf = "$n utters the words, '%s'." % incantation
    buf2 = "$n utters the words, '%s'." % spell.name

    # Stock magic.c say_spell: act((!IS_NPC(rch) && ch->class==rch->class)
    # ? buf : buf2, ...). buf there holds the real spell name, buf2 the
    # disguised incantation (the port's buf/buf2 are the same strings but
    # swapped names). An NPC's class field is never set, so it reads as 0
    # (mage); match that for an NPC caster or listener (e.g. a switched mob).
    mage = const.first_guild()
    ch_class = mage if ch.is_npc() else ch.guild
    for rch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock say_spell (magic.c 200) walks the NULL in_room's people
        rch = instance.characters[rch_id]
        rch_class = mage if rch.is_npc() else rch.guild
        send = buf2 if (not rch.is_npc() and ch_class == rch_class) else buf
        handler_game.act(send, ch, None, rch, merc.TO_VICT)


def saves_spell(level: int, victim: Living, dam_type: int) -> bool:
    """Whether ``victim`` resists a spell of ``level`` and ``dam_type``. A
    pack may answer (hooks.saving_throw); stock's is stock_saves_spell."""
    return hooks.saving_throw(level, victim, dam_type)


def stock_saves_spell(level: int, victim: Living, dam_type: int) -> bool:
    """Stock magic.c saves_spell 216-235."""
    save = 50 + (victim.level - level) * 5 - victim.saving_throw * 2
    if victim.is_affected(AffectFlag.BERSERK):
        save += game_utils.c_div(victim.level, 2)

    immunity = victim.check_immune(dam_type)
    if immunity == merc.IS_IMMUNE:
        return True
    elif immunity == merc.IS_RESISTANT:
        save += 2
    elif immunity == merc.IS_VULNERABLE:
        save -= 2

    if not victim.is_npc() and victim.guild.fMana:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        # save can be negative (high saving_throw bonus, big level gap);
        # c_div matches stock's truncating `/`. The max(5, ...) clamp just
        # below absorbs the floor-vs-truncate difference for any negative
        # save (both land below 5), but c_div is used anyway to stay
        # bit-for-bit faithful to stock rather than relying on that clamp.
        save = game_utils.c_div(9 * save, 10)
    save = max(5, min(save, 95))

    return game_utils.number_percent() < save


def saves_dispel(dis_level: int, spell_level: int, duration: int) -> bool:
    """Whether an affect of ``spell_level`` and ``duration`` holds against a
    dispel of ``dis_level``. A pack may answer (hooks.dispel_save); stock's
    is stock_saves_dispel."""
    return hooks.dispel_save(dis_level, spell_level, duration)


def stock_saves_dispel(dis_level: int, spell_level: int, duration: int) -> bool:
    """Stock magic.c saves_dispel 239-250."""
    if duration == -1:
        spell_level += 5
        # very hard to dispel permanent effects */

    save = 50 + (spell_level - dis_level) * 5
    save = max(5, min(save, 95))
    return game_utils.number_percent() < save


def check_dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """Try to dispel ``victim``'s affects of ``sn`` at ``dis_level``; True
    when they went. A pack may answer (hooks.dispel); stock's is
    stock_check_dispel."""
    return hooks.dispel(dis_level, victim, sn)


def stock_check_dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """Stock magic.c check_dispel 254-280: an affect that holds loses a level."""
    from rom24.const import skill_table

    if state_checks.is_affected(victim, sn):
        for af in victim.affected[:]:
            if af.type == sn:
                if not saves_dispel(dis_level, af.level, af.duration):
                    victim.affect_strip(sn)
                    if skill_table[sn].msg_off:
                        victim.send(skill_table[sn].msg_off + "\n")
                    return True
                else:
                    af.level -= 1
    return False


target_name: str = ""
fLogAll = False


def stock_mana_cost(ch: Living, skill: const.skill_type) -> int:
    """Stock magic.c do_cast 333-339 and skills.c do_spells 296 (the default
    of hooks.mana_cost). Stock's own mana_cost (magic.c, "temporary version")
    is used nowhere. A mob's class is new_char's 0, the mage (create_mobile
    never sets it); the port's mob has no guild at all."""
    from rom24 import const

    level = (const.first_guild() if ch.is_npc() else ch.guild).level_of(skill)  # ty: ignore[missing-union-attribute] a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
    if ch.level + 2 == level:
        return 50
    return max(skill.min_mana, game_utils.c_div(100, 2 + ch.level - level))


def skill_lookup(name: str | None) -> str | None:
    """Stock magic.c skill_lookup: the name of the first skill in skill_table that starts with ``name``
    (ignoring case), or None for no name or no match."""
    # * Prefix-match a skill/spell name against const.skill_table (stock
    # * skill_lookup); returns the canonical name, or None if nothing matches.
    from rom24.const import skill_table

    if not name:
        return None
    name = name.lower()
    for key in skill_table:
        if key.lower().startswith(name):
            return key
    return None


def find_spell(ch: Living, name: str) -> const.skill_type | None:
    """Stock magic.c find_spell: the skill that ``name`` starts, for ``ch`` to cast. A mob takes any.
    A player gets the first one it has the level for and has learned, else the first match, else None."""
    # * finds a spell the character can cast if possible */
    from rom24.const import skill_table

    found = None
    if ch.is_npc():
        return state_checks.prefix_lookup(skill_table, name)
    for key, sn in skill_table.items():
        if key.startswith(name.lower()):
            if found is None:
                found = sn
            # Stock: ch->pcdata->learned[sn] > 0 (an sset to 0 is skipped).
            if (
                ch.level >= ch.guild.level_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                and cast("Pc", ch).learned.get(key, 0)
                > 0  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
            ):
                return sn
    return found


# Cast spells at targets using a magical object.
def cast_refused(ch: Living, vo: Living | Items | None) -> bool:
    """Ask if ``ch`` may cast at another, or at an object that is not its own,
    and tell it the reason."""
    if vo is None or vo is ch:
        return False
    if not vo.is_item:
        return hooks.refused(ch, "cast", vo)
    return cast("Items", vo).in_living is not ch and hooks.refused(ch, "take", vo)


def obj_cast_spell(sn: str, level: int, ch: Living, victim: Living | None, obj: Items | None) -> None:
    """Stock magic.c obj_cast_spell: cast the spell ``sn`` at ``level`` for ``ch`` from an object (a scroll,
    wand, staff or potion). The target comes from the spell's kind, ``victim`` and ``obj``, and when
    none fits ``ch`` is told "You can't do that." Nothing happens for an unknown spell or when a pack
    refuses ("invoke"). An offensive spell makes a victim that is not the caster's follower hit back."""
    from rom24 import const, fight

    target = merc.TARGET_NONE
    vo = None
    # Stock magic.c obj_cast_spell (587-588): `if ( sn <= 0 ) return;`,
    # silently. That covers an empty slot, an unknown spell (skill_lookup's
    # -1) and "reserved" (sn 0, the only entry whose spell_fun is 0, the
    # port's SPELL_FUN_NULL), so the bad-sn bug at 590-594 never fires for a
    # name. A skill's spell_fun is spell_null, which the port stores as
    # None: it runs below and prints "That's not a spell!" (magic.c
    # spell_null 3718-3722).
    if not sn or sn not in const.skill_table or const.skill_table[sn].spell_fun is const.SPELL_FUN_NULL:
        return
    if hooks.refused(ch, "invoke", ch.in_room):
        return
    skill = const.skill_table[sn]
    from rom24 import magic

    # The test above returned for SPELL_FUN_NULL, and "or" swaps
    # spell_null's None for magic.spell_null. No skill holds the "NULL"
    # text: read_tables puts SPELL_FUN_NULL in its place before it builds
    # the skill.
    spell_fun = cast("SpellFun", skill.spell_fun or magic.spell_null)
    if skill.target == merc.TAR_IGNORE:
        vo = None
    elif skill.target == merc.TAR_CHAR_OFFENSIVE:
        if not victim:
            victim = ch.fighting
        if not victim:
            ch.send("You can't do that.\n")
            return
        if fight.is_safe(ch, victim) and ch != victim:
            ch.send("Something isn't right...\n")
            return
        vo = victim
        target = merc.TARGET_CHAR
    elif skill.target == merc.TAR_CHAR_DEFENSIVE or skill.target == merc.TAR_CHAR_SELF:
        if not victim:
            victim = ch
        vo = victim
        target = merc.TARGET_CHAR
    elif skill.target == merc.TAR_OBJ_INV:
        if not obj:
            ch.send("You can't do that.\n")
            return
        vo = obj
        target = merc.TARGET_ITEM
    elif skill.target == merc.TAR_OBJ_CHAR_OFF:
        if not victim and not obj:
            if ch.fighting:
                victim = ch.fighting
            else:
                ch.send("You can't do that.\n")
                return
        if victim:
            if fight.is_safe_spell(ch, victim, False) and ch != victim:
                ch.send("Somehting isn't right...\n")
                return
            vo = victim
            target = merc.TARGET_CHAR
        else:
            vo = obj
            target = merc.TARGET_ITEM
    elif skill.target == merc.TAR_OBJ_CHAR_DEF:
        if not victim and not obj:
            vo = ch
            target = merc.TARGET_CHAR
        elif victim:
            vo = victim
            target = merc.TARGET_CHAR
        else:
            vo = obj
            target = merc.TARGET_ITEM
    else:
        print("BUG: Obj_cast_spell: bad target for sn %s." % sn)
        return
    # Stock magic.c obj_cast_spell: `target_name = "";` sets the global
    # do_cast fills, so a scroll or wand never sees the last cast's argument.
    global target_name
    target_name = ""
    spell_fun(sn, level, ch, vo, target)
    if (
        (
            skill.target == merc.TAR_CHAR_OFFENSIVE
            or (skill.target == merc.TAR_OBJ_CHAR_OFF and target == merc.TARGET_CHAR)
        )
        and victim != ch
        and cast("Living", victim).master != ch.instance_id  # each of these two targets set victim above, or returned
    ):
        for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock obj_cast_spell (magic.c 704) walks the NULL in_room's people
            vch = instance.characters.get(vch_id)
            if vch is None:  # extracted earlier in this loop
                continue
            if victim == vch and not victim.fighting:
                fight.check_killer(victim, ch)
                fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
                break
