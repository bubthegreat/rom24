"""The Timekeeper's people: Toller, Midian at the End of Time, and the clock
tattoos he gives (KBK iprog.c 875-897, mprog.c 1102-1275)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, instance, merc, object_creator

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living
    from rom24.prog_context import Ctx

MIDIAN, TOLLERS = 31000, (31013, 31028)
BOX, JOURNAL, WATCH = 31000, 31001, 31056
PIECES = (31010, 31016, 31026, 31030, 31036, 31047, 31048)  # the seven pieces of Midian's last work
CLOCK, TWINNED_CLOCK, TRUE_BOON = 31058, 31059, 31060

act = handler_game.act


def _kbk() -> ModuleType:
    return api.pack_module("kbk/lib/progs_helpers.py")


def _say(mob: Npc, text: str) -> None:
    _kbk().command(mob, "say", text)


def _carried(ch: Living) -> list[Items]:
    return [instance.items[number] for number in ch.inventory[:] if number in instance.items]


@api.on_fight(obj=CLOCK)
@api.on_fight(obj=TWINNED_CLOCK)
def fight_prog_clock_tattoo(ctx: Ctx) -> None:
    """KBK iprog.c 875-897: while worn, the tattoo sometimes hastes its
    wearer; the twinned one more often."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if not _kbk().is_worn(obj) or ch.fighting is None or ch.is_affected(api.AffectFlag.HASTE):
        return
    threshold = 92 if obj.vnum == TWINNED_CLOCK else 96
    if game_utils.number_percent() > threshold:
        act("The clock tattoo on $n's skin ticks suddenly, racing.", ch, obj, None, merc.TO_ROOM)
        act(
            "The clock tattoo on your skin ticks suddenly faster, and the moment opens around you!",
            ch, obj, None, merc.TO_CHAR,
        )
        handler_magic.obj_cast_spell("haste", obj.level, ch, ch, obj)


def speech_prog_toller(ctx: Ctx) -> None:
    """KBK mprog.c 1112-1138: Toller's story, drawn out by what is said
    (the words are matched as said, as KBK's strstr does)."""
    mob, ch, speech = cast("Npc", ctx.mob), cast("Living", ctx.actor), ctx.arg
    if ch.is_npc():
        return
    if "hello" in speech or "toller" in speech or "who" in speech:
        act("$n startles, as though waking from a deep study, and stares at you.", mob, None, ch, merc.TO_VICT)
        _say(mob, "You -- you can see me?  Speak to me?  He cannot, not for years now.")
        _say(mob, "I am Toller.  Once I was Midian's dearest friend.  Ask me of him, if you have the time.")
        return
    if "midian" in speech or "friend" in speech:
        _say(mob, "Thirty years we were close, he and I, two timekeepers who loved the shape of an hour.")
        _say(
            mob,
            "Then Elia died, and something in him died with her, and he ran -- sideways, into the years themselves."
            "  I have chased him ever since.",
        )
        _say(mob, "And he no longer knows my face.  Say 'help', if you would aid me before it is too late.")
        return
    if "help" in speech or "elia" in speech or "journal" in speech:
        _say(mob, "Then bring me Elia's journal.  He kept it, in the cottage by the pond, in the early years.")
        _say(mob, "I need to look upon her hand once more, and remember why I follow.  Bring it to me, and I will tell you the rest.")


def give_prog_toller(ctx: Ctx) -> None:
    """KBK mprog.c 1140-1162: Elia's journal brings out the truth; Toller
    gives back what he is given."""
    mob, ch, obj = cast("Npc", ctx.mob), cast("Living", ctx.actor), cast("Items", ctx.obj)
    if ch.is_npc():
        return
    if obj.vnum != JOURNAL:
        _say(mob, "No -- this is not what I asked of you.")
    else:
        act("$n takes the journal in both hands and opens it as though it might break.", mob, None, ch, merc.TO_VICT)
        _say(mob, "Her hand.  Yes.  I had begun to forget the shape of it.")
        _say(
            mob,
            "Listen, then, since you can hear me.  I am the friend Midian does not know he is running from, and I will"
            " not reach him in time -- I feel it.",
        )
        _say(
            mob,
            "When it ends, an outside hand must close the wound, and pay for it from outside.  I mean to be that hand."
            "  He will never know it was me.",
        )
        _say(
            mob,
            "Carry the truth for me: tell it, when it matters, that it was Toller who followed.  Now take her journal"
            " back -- it is yours to keep safe, not mine.",
        )
    mob.get(obj)
    ch.put(obj)


for _vnum in TOLLERS:
    api.on_speech(_vnum)(speech_prog_toller)
    api.on_give(_vnum)(give_prog_toller)


def _reward(ch: Living, vnum: int) -> None:
    """KBK create_object(get_obj_index(vnum), 52), then obj_to_char."""
    ch.put(object_creator.create_item(instance.item_templates[vnum], 52))


def _younger(ch: Living, hours: int) -> None:
    """KBK ``ch->played -= hours * 3600``, not below 0. A mob has none to lose."""
    if not ch.is_npc():
        pc = cast("Pc", ch)
        pc.played = max(pc.played - hours * 3600, 0)


@api.on_give(MIDIAN)
def give_prog_midian_end(ctx: Ctx) -> None:
    """KBK mprog.c 1171-1275: Elia's box with the seven pieces ends Midian's
    flight; with Toller's watch too, the true ending."""
    mob, ch, obj = cast("Npc", ctx.mob), cast("Living", ctx.actor), cast("Items", ctx.obj)
    if ch.is_npc():
        return
    if obj.vnum != BOX:
        act("$n turns $p aside with a distracted hand.", mob, obj, ch, merc.TO_VICT)
        _say(mob, "This is not the vessel.  Bring me Elia's box, and everything that belongs inside it.")
        return
    inside = {instance.items[number].vnum for number in obj.inventory if number in instance.items}
    if not all(piece in inside for piece in PIECES):
        _say(
            mob,
            "The work is not whole.  Seven pieces the box was made to carry, and I feel gaps in it still.  Go back."
            "  Finish it, and return to me.",
        )
        mob.get(obj)
        ch.put(obj)
        return
    has_watch = any(item.vnum == WATCH for item in _carried(ch))
    obj.extract()
    if has_watch:
        act(
            "$n takes the assembled work in trembling hands, and for the first time his ancient eyes truly see you --"
            " and then, past you, someone you cannot.",
            mob, None, ch, merc.TO_VICT,
        )
        _say(mob, "Toller.  It was Toller, all along.  Oh, my friend -- and you carried what he gave.")
        _say(mob, "Then it can be mended without unmaking me.  Elia lives.  I live.  All of it holds -- all but the one who paid.")
        act("A vast, gentle unwinding passes through the dark, and the trap comes undone around you both.", mob, None, ch, merc.TO_VICT)
        watch = next(item for item in _carried(ch) if item.vnum == WATCH)
        watch.extract()
        _younger(ch, 100)
        ch.perm_stat[merc.STAT_CON] = min(ch.perm_stat[merc.STAT_CON] + 2, ch.get_max_train(merc.STAT_CON))
        ch.perm_stat[merc.STAT_STR] = min(ch.perm_stat[merc.STAT_STR] + 1, ch.get_max_train(merc.STAT_STR))
        _reward(ch, TWINNED_CLOCK)
        _reward(ch, TRUE_BOON)
        ch.send(
            "Years lift off you like a held breath let go; your body steadies and strengthens, and a twinned clock"
            " settles warm upon your skin.\n"
        )
        return
    act(
        "$n takes the assembled work in trembling hands, and something in his ancient face eases at last.",
        mob, None, ch, merc.TO_VICT,
    )
    _say(mob, "It is whole.  I can close the wound the only way left to me -- by taking the hand that made it out of time entirely.")
    _say(mob, "It is a fair price, and mine to pay.  Go now, and be a little less old for the carrying of it.")
    act("A vast, gentle unwinding passes through the dark, and Midian is simply, mercifully gone.", mob, None, ch, merc.TO_VICT)
    _younger(ch, 50)
    ch.perm_stat[merc.STAT_CON] = min(ch.perm_stat[merc.STAT_CON] + 2, ch.get_max_train(merc.STAT_CON))
    _reward(ch, CLOCK)
    ch.send("Years lift off you like a held breath let go; your body steadies, and a small clock settles warm upon your skin.\n")
