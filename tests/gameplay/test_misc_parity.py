"""Task 14: small crashers, one test per bullet.

Each test reproduces a bug that crashes or silently misbehaves against stock
ROM 2.4b6, then (after the fix) exercises the corrected behavior. Tests run
commands through ``ch.interpret()`` via the ``run()`` helper, which calls the
command dispatcher directly (not through ``comm.process_input()``), so a
crashing command raises its exception straight into the test instead of being
swallowed by ``boundary.guard``.
"""
from types import SimpleNamespace

from helpers import make_pc, spawn_mob, spawn_item, run

from rom24 import merc, handler_pc, comm, nanny, shop_utils, interp
from rom24.flags import PlrFlag


def test_nanny_timecode_login_does_not_crash(monkeypatch):
    """nanny.py: con_get_timecode used ch_dummy.trust after `del ch_dummy`
    (UnboundLocalError) on the 2FA success path."""

    class _FakeAuth:
        def verify(self, code):
            return True

    class _StandInDesc:
        """Minimal stand-in descriptor, same shape as test_error_boundaries._LiveDesc."""

        def __init__(self):
            self.character = SimpleNamespace(
                name="Miscbug14",
                stub={"auth": _FakeAuth()},
                auth=_FakeAuth(),
                failed_attempts=0,
                send=lambda text: None,
            )
            self.sent = []
            self.connected = None
            self.host = "127.0.0.1"  # comm.init_descriptor sets it; the sites line reads it

        def get_command(self):
            return "123456"

        def send(self, text):
            self.sent.append(text)

        def addrport(self):
            return "test@host"

        def set_connected(self, state):
            self.connected = state

    loaded = SimpleNamespace(name="Miscbug14", trust=0, pwd="")
    loaded.is_immortal = lambda: False
    loaded.do_help = lambda *_args: None
    loaded.remove_from_char_list = lambda: None

    monkeypatch.setattr(handler_pc.Pc, "load", classmethod(lambda cls, name: loaded))
    monkeypatch.setattr(comm, "check_playing", lambda d, name: False)
    monkeypatch.setattr(comm, "check_reconnect", lambda d, name, conn: False)
    monkeypatch.setattr(merc, "descriptor_list", [])

    d = _StandInDesc()

    nanny.con_get_timecode(d)  # must not raise UnboundLocalError

    assert d.character is loaded
    assert d.connected is nanny.con_read_motd


def test_compare_single_item_against_worn(booted_world):
    """do_compare: the no-second-arg branch looped over ch.inventory (ids,
    not Items) and mixed a set with an int bitmask, crashing on any item."""
    pc = make_pc(name="Comparer")
    vest_worn = spawn_item(616, pc)   # a leather vest (ITEM_ARMOR, body)
    vest_carried = spawn_item(616, pc)
    run(pc, "wear vest")
    assert vest_worn.equipped_to or vest_carried.equipped_to

    # Stock get_obj_carry skips worn objects, so "vest" is the carried one.
    out = run(pc, "compare vest")

    assert "aren't wearing anything comparable" not in out.lower(), out
    assert "itself" not in out.lower(), out  # compared against the worn vest
    assert "look" in out.lower(), out


def test_recall_keeps_move_an_integer(booted_world):
    """do_recall: `ch.move /= 2` promotes move to a float; stock does integer
    division."""
    pc = make_pc(name="Recaller", room_vnum=merc.ROOM_VNUM_SCHOOL)
    pc.move = 11

    run(pc, "recall")

    assert pc.move == 5
    assert isinstance(pc.move, int), "recall made move a float: %r" % pc.move


def test_buy_keeps_shopkeeper_gold_integer(booted_world):
    """do_buy: `keeper.gold += cost * number / 100` promotes gold to a float."""
    pc = make_pc(name="GoldBuyer", room_vnum=3010)
    pc.gold = 100
    pc.silver = 100
    keeper = shop_utils.find_keeper(pc)

    run(pc, "buy torch")

    assert isinstance(keeper.gold, int), "shopkeeper gold became a float: %r" % keeper.gold
    assert isinstance(keeper.silver, int), "shopkeeper silver became a float: %r" % keeper.silver


def test_practice_multiword_skill_without_quotes(booted_world):
    """do_practice: an extra read_word() call truncated the argument to its
    first word before the skill lookup. Most multi-word skills still resolve
    correctly by accident (their own first word is trivially a prefix of
    themselves), but "cure light" truncates to "cure", and "cure blindness"
    sorts earlier in skill_table and also starts with "cure" -- so the
    truncated lookup silently practiced the wrong skill. Quoting the full
    name ('cure light') was the only way to avoid the truncation."""
    pc = make_pc(name="Practicer", guild="cleric", level=20)
    spawn_mob(3020, pc.in_room)   # a practice-giver (ACT_PRACTICE)
    pc.learned["cure light"] = 1
    pc.learned["cure blindness"] = 1
    pc.practice = 5

    run(pc, "practice cure light")

    assert pc.learned["cure light"] > 1, (
        "practiced the wrong (shadowed) skill: cure light=%r cure blindness=%r"
        % (pc.learned["cure light"], pc.learned["cure blindness"])
    )
    assert pc.learned["cure blindness"] == 1


def test_buy_multiplier_syntax(booted_world):
    """do_buy: `buy 3*torch` (stock's N*item syntax) was unsupported; the port
    used dot-syntax (N.item) number parsing instead of mult_argument. Torches
    are stocked with the shop's "infinite restock" attribute, so no extra
    stock needs to be staged -- this also avoids leaving leftover duplicate
    (vnum, short_descr) items in the grocer's permanent, session-shared
    inventory for other tests (e.g. test_shop.py's `list`) to trip over."""
    pc = make_pc(name="MultiBuyer", room_vnum=3010)
    pc.gold = 100
    pc.silver = 100
    count0 = len(list(pc.inventory))

    out = run(pc, "buy 3*torch")

    assert len(list(pc.inventory)) == count0 + 3, "buy N*item purchased wrong count: %r" % out


def test_description_plain_text_replaces(booted_world):
    """do_description: plain `description <text>` never set anything; only
    the +/- branches wrote to ch.description."""
    pc = make_pc(name="Describer")
    pc.description = "old text.\n"

    run(pc, "description a tall warrior stands here.")

    assert pc.description == "a tall warrior stands here.\n", repr(pc.description)


def test_get_furniture_guard_blocks_only_the_occupied_item(booted_world):
    """handler_item.get_item: the furniture-in-use guard checked whether the
    sat-on item's id was *anywhere* in the room's items (nearly always true),
    blocking every `get` whenever anyone sat on anything. Stock only blocks
    getting the exact object a character is on.

    Names are made unique (chairmisc14 / trinketmisc14): the default room is
    shared across the whole session, and other tests leave their own
    same-named "bag"/"lantern" items lying around in it.
    """
    sitter = make_pc(name="FurnSitter14")
    getter = make_pc(name="FurnGetter14")
    room = sitter.in_room
    seat = spawn_item(3032, room)     # stand-in "chair": a bag, renamed unique
    seat.name = "chairmisc14"
    seat.short_descr = "a stand-in chair"
    other = spawn_item(3031, room)    # unrelated item: a lantern, renamed unique
    other.name = "trinketmisc14"
    other.short_descr = "a stand-in trinket"
    sitter.on = seat.instance_id

    out_other = run(getter, "get trinketmisc14")
    assert other.instance_id in getter.inventory, "unrelated item blocked: %r" % out_other

    out_seat = run(getter, "get chairmisc14")
    assert "appears to be using" in out_seat.lower(), "guard did not fire: %r" % out_seat
    assert seat.instance_id not in getter.inventory


def test_flag_plr_sets_and_removes(booted_world):
    """do_flags: registered at POS_RESTING/LOG_NORMAL (stock is
    POS_DEAD/LOG_ALWAYS); the plr branch's double-negative existence check
    meant every known flag was reported as nonexistent.

    PLR_HOLYLIGHT is settable=FALSE in stock's plr_flags table (tables.c).
    do_flag's non-settable-preserve rule (flags.c do_flag: a flag whose
    table entry has settable==FALSE, once already set, is force-kept and
    the requested operation is skipped for it) makes it a one-way sticky
    flag: "+holylight" can add it, but "-holylight" cannot remove it
    afterwards. That is stock behavior (Task 5), not a bug."""
    target = make_pc(name="Flaggable")
    wizard = make_pc(name="Flagwizard", level=merc.L4)

    cmd = interp.cmd_table["flag"]
    assert cmd.position == merc.POS_DEAD
    assert cmd.log == merc.LOG_ALWAYS

    # Stock flags.c 55-58: the operator is its own word ("+ holylight");
    # "+holylight" would take the flag with it (Task 18).
    run(wizard, "flag char flaggable plr + holylight")
    assert target.act & PlrFlag.HOLYLIGHT

    run(wizard, "flag char flaggable plr - holylight")
    assert target.act & PlrFlag.HOLYLIGHT  # sticky: settable=FALSE


def test_flag_plr_sets_and_removes_spaced_operator(booted_world):
    """do_flags: stock one_argument only recognizes the +/-/= operator as a
    SEPARATE token ("flag char <pc> plr + holylight"); an attached
    "+holylight" is a no-op in stock (one_argument reads it as a single
    throwaway word). Task 18 made the port do the same.

    Uses "permit", the one plr_flags entry with settable=TRUE in stock's
    table (tables.c), since (see test_flag_plr_sets_and_removes) most plr
    flags -- including holylight -- are one-way sticky and cannot be
    removed via `flag` once set."""
    target = make_pc(name="Flaggable2")
    wizard = make_pc(name="Flagwizard2", level=merc.L4)

    run(wizard, "flag char flaggable2 plr + permit")
    assert target.act & PlrFlag.PERMIT

    run(wizard, "flag char flaggable2 plr - permit")
    assert not target.act & PlrFlag.PERMIT


def test_new_pc_condition_not_drunk_or_starving(booted_world):
    """handler_pc.Pc.__init__: condition=[48, 48, 48, 0] put 48 at DRUNK (0)
    and 0 at HUNGER (3); stock starts DRUNK at 0 and THIRST/FULL/HUNGER at 48."""
    pc = handler_pc.Pc("Freshling")

    assert pc.condition[merc.COND_DRUNK] == 0
    assert pc.condition[merc.COND_FULL] == 48
    assert pc.condition[merc.COND_THIRST] == 48
    assert pc.condition[merc.COND_HUNGER] == 48
