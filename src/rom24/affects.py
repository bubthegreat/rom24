"""Affects on a character: add, join, remove, check, modify and strip (stock handler.c)."""
from __future__ import annotations

import copy
import logging
from typing import TYPE_CHECKING

from rom24 import const, game_utils, handler_game, hooks, instance, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:

    from rom24.living import Living

logger = logging.getLogger(__name__)

# Stock handler.c affect_modify 984: `static int depth;`, the guard against
# recursion when a wield grown too heavy is dropped. The port read this
# global without defining it (NameError).
depth = 0


class Affects:
    """The part of a character that holds its affects (``affected``) and the bits they set (``affected_by``)."""
    affected: list[handler_game.AFFECT_DATA]
    affected_by: AffectFlag

    # Affects is mixed into Living only (living.py), so the methods that
    # read a character's other parts take a Living.
    def __init__(self, **kwargs: object) -> None:
        super().__init__()
        self.affected = []
        self.affected_by = AffectFlag(0)
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]

    def is_affected(self, aff: const.skill_type | str | int) -> bool | int:
        """Is it on the character? A skill (its row or its name) gives True when an affect of that skill is on.
        A number is an AffectFlag bit, and gives the bit when set (0 when not)."""
        if isinstance(aff, const.skill_type):
            aff = aff.name
        if isinstance(aff, str):
            return (
                True if [paf for paf in self.affected if paf.type == aff][:1] else False
            )
        return self.affected_by & aff

    def affect_add(self: Living, paf: handler_game.AFFECT_DATA) -> None:
        """Stock handler.c affect_to_char: put a copy of ``paf`` first in ``affected`` and apply it.
        A pack may refuse it first (hooks.affect_refused), and nothing is added."""
        if hooks.affect_refused(self, paf):
            return
        paf_new = handler_game.AFFECT_DATA()
        paf_new.__dict__ = paf.__dict__.copy()
        paf_new.packs = copy.deepcopy(paf.packs)  # its own, as stock's struct copy
        # Stock handler.c affect_to_char 1109-1110: the new affect goes at
        # the head of ch->affected (newest first). The port appended.
        self.affected.insert(0, paf_new)
        self.affect_modify(paf_new, True)
        return

    # * Add or enhance an affect.
    def affect_join(self: Living, paf: handler_game.AFFECT_DATA) -> None:
        """Stock handler.c affect_join: add ``paf``, and fold in an affect of the same skill already on.
        The level is the mean of both, the modifier is the sum, and the duration comes from
        hooks.joined_duration. The old affect is removed first."""
        for paf_old in self.affected:
            if paf_old.type == paf.type:
                paf.level = game_utils.c_div(paf.level + paf_old.level, 2)
                paf.duration = hooks.joined_duration(paf_old, paf, self)
                paf.modifier += paf_old.modifier
                self.affect_remove(paf_old)
                break

        self.affect_add(paf)
        return

    # * Remove an affect from a char.
    def affect_remove(self: Living, paf: handler_game.AFFECT_DATA) -> None:
        """Stock handler.c affect_remove: undo ``paf``, take it off ``affected`` and set its bit again if
        something else still gives it. Logs an error and stops if the character has no such affect."""
        if not self.affected:
            logger.error("BUG: Affect_remove: no affect.")
            return

        self.affect_modify(paf, False)
        where = paf.where
        vector = paf.bitvector

        if paf not in self.affected:
            logger.error("Affect_remove: cannot find paf.")
            return
        self.affected.remove(paf)
        self.affect_check(where, vector)
        hooks.character_affect_ended(self, paf)
        return

    def affect_check(self: Living, where: int, vector: int) -> None:
        """Stock handler.c affect_check: after an affect goes, set the bit ``vector`` of ``where`` again if
        another affect gives it. It looks at the character's affects, then at worn items (and, for an
        item not enchanted, at its template). Object and weapon bits are not kept on the character."""
        if where in [merc.TO_OBJECT, merc.TO_WEAPON] or not vector:
            return

        for paf in self.affected:
            if paf.where == where and paf.bitvector == vector:
                if where == merc.TO_AFFECTS:
                    self.affected_by |= vector
                elif where == merc.TO_IMMUNE:
                    self.imm_flags |= vector
                elif where == merc.TO_RESIST:
                    self.res_flags |= vector
                elif where == merc.TO_VULN:
                    self.vuln_flags |= vector
                return

        for item_id in self.inventory[:]:
            item = instance.items[item_id]
            if not item.equipped_to:
                continue
            for paf in item.affected:
                if paf.where == where and paf.bitvector == vector:
                    if where == merc.TO_AFFECTS:
                        self.affected_by |= vector
                    elif where == merc.TO_IMMUNE:
                        self.imm_flags |= vector
                    elif where == merc.TO_RESIST:
                        self.res_flags |= vector
                    elif where == merc.TO_VULN:
                        self.vuln_flags |= vector
                    return
            if item.enchanted:
                continue
            for paf in instance.item_templates[item.vnum].affected:
                if paf.where == where and paf.bitvector == vector:
                    if where == merc.TO_AFFECTS:
                        self.affected_by |= vector
                    elif where == merc.TO_IMMUNE:
                        self.imm_flags |= vector
                    elif where == merc.TO_RESIST:
                        self.res_flags |= vector
                    elif where == merc.TO_VULN:
                        self.vuln_flags |= vector
                    return

    # * Apply or remove an affect to a character.
    def affect_modify(self: Living, paf: handler_game.AFFECT_DATA, fAdd: bool) -> None:
        """Stock handler.c affect_modify: apply (``fAdd``) or undo one affect: its bit, then its change
        to a stat, mana, hit points, moves, armor, hitroll, damroll or saves. An APPLY_ type that a pack
        adds goes to hooks.affect_location. Then a main-hand weapon too heavy for the character is
        dropped (hooks.weapon_too_heavy), once, not again from inside that drop."""
        mod = paf.modifier
        if fAdd:
            if paf.where == merc.TO_AFFECTS:
                self.affected_by |= paf.bitvector
            elif paf.where == merc.TO_IMMUNE:
                self.imm_flags |= paf.bitvector
            elif paf.where == merc.TO_RESIST:
                self.res_flags |= paf.bitvector
            elif paf.where == merc.TO_VULN:
                self.vuln_flags |= paf.bitvector
        else:
            if paf.where == merc.TO_AFFECTS:
                self.affected_by &= ~paf.bitvector
            elif paf.where == merc.TO_IMMUNE:
                self.imm_flags &= ~paf.bitvector
            elif paf.where == merc.TO_RESIST:
                self.res_flags &= ~paf.bitvector
            elif paf.where == merc.TO_VULN:
                self.vuln_flags &= ~paf.bitvector
            mod = 0 - mod

        if paf.location == merc.APPLY_NONE:
            pass
        elif paf.location == merc.APPLY_STR:
            self.mod_stat[merc.STAT_STR] += mod
        elif paf.location == merc.APPLY_DEX:
            self.mod_stat[merc.STAT_DEX] += mod
        elif paf.location == merc.APPLY_INT:
            self.mod_stat[merc.STAT_INT] += mod
        elif paf.location == merc.APPLY_WIS:
            self.mod_stat[merc.STAT_WIS] += mod
        elif paf.location == merc.APPLY_CON:
            self.mod_stat[merc.STAT_CON] += mod
        elif paf.location == merc.APPLY_SEX:
            self.sex += mod
        elif paf.location == merc.APPLY_CLASS:
            pass
        elif paf.location == merc.APPLY_LEVEL:
            pass
        elif paf.location == merc.APPLY_AGE:
            pass
        elif paf.location == merc.APPLY_HEIGHT:
            pass
        elif paf.location == merc.APPLY_WEIGHT:
            pass
        elif paf.location == merc.APPLY_MANA:
            self.max_mana += mod
        elif paf.location == merc.APPLY_HIT:
            self.max_hit += mod
        elif paf.location == merc.APPLY_MOVE:
            self.max_move += mod
        elif paf.location == merc.APPLY_GOLD:
            pass
        elif paf.location == merc.APPLY_EXP:
            pass
        elif paf.location == merc.APPLY_AC:
            for i in range(4):
                self.armor[i] += mod
        elif paf.location == merc.APPLY_HITROLL:
            self.hitroll += mod
        elif paf.location == merc.APPLY_DAMROLL:
            self.damroll += mod
        elif paf.location == merc.APPLY_SAVES:
            self.saving_throw += mod
        elif paf.location == merc.APPLY_SAVING_ROD:
            self.saving_throw += mod
        elif paf.location == merc.APPLY_SAVING_PETRI:
            self.saving_throw += mod
        elif paf.location == merc.APPLY_SAVING_BREATH:
            self.saving_throw += mod
        elif paf.location == merc.APPLY_SAVING_SPELL:
            self.saving_throw += mod
        elif paf.location == merc.APPLY_SPELL_AFFECT:
            pass
        elif hooks.affect_location(self, paf.location, mod):
            pass
        else:
            logger.error("Affect_modify: unknown location %d." % paf.location)
            return
        #
        # * Check for weapon wielding.
        # * Guard against recursion (for weapons with affects).
        wield = self.slots.main_hand
        if (
            not self.is_npc()
            and wield
            and wield.get_weight()
            > hooks.wield_weight(self)
        ):
            global depth
            if depth == 0:
                depth += 1
                # try/finally: an exception mid-drop must not leave the
                # guard set, or no later wield would ever drop.
                try:
                    hooks.weapon_too_heavy(self, wield)
                finally:
                    depth -= 1
        return

    # * Strip all affects of a given sn.
    def affect_strip(self: Living, sn: str) -> None:
        """Stock handler.c affect_strip: remove every affect of the skill named ``sn``."""
        for paf in self.affected[:]:
            if paf.type == sn:
                self.affect_remove(paf)
        return
