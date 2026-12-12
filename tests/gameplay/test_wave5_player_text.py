"""Player text prints as typed everywhere (parity wave 5, Task 9;
wave-5 backlog, Text item 1).

Stock ROM 2.4b6 has no colour codes and no escapes: send_to_char,
page_to_char, write_to_buffer and act_new (comm.c) copy text byte for
byte, so "]]" and "[[" that a player types print as two brackets. The
port's own strings write a literal "[" or "]" as "[[" or "]]", and the
colour pass (miniboa telnet.send -> terminal.color_convert) reads those
two escapes even with colour codes off (settings.COLOR_CODES). So every
place where player-set text joins port text puts the player's text
through terminal.as_typed, which doubles its brackets, and the colour
pass gives them back as typed.

With colour codes on (an owner toggle), as_typed leaves the text as it
is, so a player's text reaches the colour pass unchanged, exactly as
before this task.

These tests read the bytes a real TelnetClient would put on the wire.
"""

import logging
import time
from types import SimpleNamespace

import pytest

from rom24 import comm, fight, handler_game, handler_room, instance, merc, settings
from rom24.miniboa import terminal

from tests.gameplay.helpers import make_pc, spawn_item, spawn_mob
from tests.gameplay.wire import on_the_wire, wire_text
from rom24.flags import AffectFlag, ContainerFlag, FurnitureFlag

TEXT = "a ]]b[[ c"
# What the colour pass makes of TEXT when nothing escapes it: the bug.
LOST = "a ]b[ c"

RABBIT = 3709  # school.are "the rabbit": no spec_fun, no act triggers
SWORD = 3022  # midgaard.are "a long sword": no extra descriptions
BAG = 3032  # midgaard.are "a bag"
JUKEBOX = 3200  # midgaard.are "the juke"
ESME = 3150  # a shop keeper, open 0-23
EAGLE = 3095  # a pet (ACT_PET)
PET_SHOP = 3031  # Midgaard's pet shop; its pets wait in 3032


@pytest.fixture
def w(booted_world, monkeypatch):
    """An implementor and a mortal in mud school's entrance, each on a real
    TelnetClient, with a rabbit and a sword in the room. A second
    implementor in Midgaard's temple listens on wiznet.

    The implementor is a mage, so a spell runs at his full level (60). A
    warrior casts at 3/4 level (magic.c do_cast 548-552: 45), and
    locate object then skips an object whenever number_percent() > 90
    (magic.c 3602), which made locate_object_carrier pass only by seed
    luck."""
    imp = make_pc(name="Wireimp", guild="mage", level=60)
    mort = make_pc(name="Wiremort", level=10)
    wiz = make_pc(name="Wirewiz", level=60, room_vnum=merc.ROOM_VNUM_TEMPLE)
    # A note stamped at the clock's default 0 reads as already read
    # (notes.hide_note), so start the clock as the game loop does.
    monkeypatch.setattr(merc, "current_time", int(time.time()))
    mob = spawn_mob(RABBIT, imp.in_room)
    mob.name = "wiremob"
    mob.start_pos = mob.position
    item = spawn_item(SWORD, imp.in_room)
    item.name = "wireitem"
    item.extra_descr = []
    try:
        with on_the_wire(monkeypatch, imp, mort, wiz, first_fileno=61) as (d_imp, d_mort, d_wiz):
            yield SimpleNamespace(
                imp=imp, mort=mort, wiz=wiz, d_imp=d_imp, d_mort=d_mort, d_wiz=d_wiz, mob=mob, item=item
            )
    finally:
        if item.instance_id in instance.items:
            item.extract()
        if mob.instance_id in instance.characters:
            mob.extract(True)


def _imp_sees(w, command):
    return wire_text(w.d_imp, w.imp, command)


def _mort_sees(w, command):
    return wire_text(w.d_mort, w.mort, command)


def _mort_hears(w, command):
    """What the mortal gets when the imp runs ``command``."""
    w.d_mort.send_buffer = ""
    w.imp.interpret(command)
    return w.d_mort.send_buffer


def _imp_hears(w, command):
    """What the imp gets when the mortal runs ``command``."""
    w.d_imp.send_buffer = ""
    w.mort.interpret(command)
    return w.d_imp.send_buffer


def _prompt(w, pc):
    d = w.d_imp if pc is w.imp else w.d_mort
    d.send_buffer = ""
    comm.bust_a_prompt(pc)
    return d.send_buffer


# --- titles (act_info.c do_who 2071, do_whois 1873, do_score 1410,
#     show_char_to_char_0 275) -----------------------------------------------


def title_in_who(w):
    w.mort.interpret("title " + TEXT)
    return _imp_sees(w, "who"), "Wiremort %s\r\n" % TEXT


def title_in_whois(w):
    w.mort.interpret("title " + TEXT)
    return _imp_sees(w, "whois wiremort"), "Wiremort %s\r\n" % TEXT


def title_in_score(w):
    w.mort.interpret("title " + TEXT)
    return _mort_sees(w, "score"), "You are Wiremort %s, level 10" % TEXT


def title_in_the_room(w):
    w.mort.interpret("title " + TEXT)
    return _imp_sees(w, "look"), "Wiremort %s is here.\r\n" % TEXT


# --- the prompt (comm.c bust_a_prompt 1317-1451; act_info.c do_prompt 896) --


def prompt_text(w):
    w.mort.interpret("prompt " + TEXT)
    return _prompt(w, w.mort), TEXT + " "


def prompt_set(w):
    return _mort_sees(w, "prompt " + TEXT), "Prompt set to %s \r\n" % TEXT


def prefix_after_the_prompt(w):
    w.imp.prompt = "<P> "
    w.imp.interpret("prefix " + TEXT)
    return _prompt(w, w.imp), "<P> " + TEXT


def prefix_after_the_default_prompt(w):
    w.imp.prompt = ""
    w.imp.interpret("prefix " + TEXT)
    return _prompt(w, w.imp), "mv> " + TEXT


# --- prefix (act_wiz.c do_prefix 4369, 4374) --------------------------------


def prefix_set(w):
    return _imp_sees(w, "prefix " + TEXT), "Prefix set to %s.\r\n" % TEXT


def prefix_changed(w):
    w.imp.interpret("prefix old")
    return _imp_sees(w, "prefix " + TEXT), "Prefix changed to %s.\r\n" % TEXT


# --- notes (note.c parse_note: read 601-608, list 662, show 906-912) --------


def _write_note(w):
    for line in ("note to all " + TEXT, "note subject " + TEXT, "note + " + TEXT):
        w.mort.interpret(line)


def note_read_subject(w):
    _write_note(w)
    w.mort.interpret("note post")
    return _imp_sees(w, "note read"), "Wiremort: %s\r\n" % TEXT


def note_read_to(w):
    _write_note(w)
    w.mort.interpret("note post")
    return _imp_sees(w, "note read"), "To: all %s\r\n" % TEXT


def note_read_text(w):
    _write_note(w)
    w.mort.interpret("note post")
    return _imp_sees(w, "note read"), "\r\n%s\r\n" % TEXT


def note_list(w):
    _write_note(w)
    w.mort.interpret("note post")
    return _imp_sees(w, "note list"), "Wiremort: %s\r\n" % TEXT


def note_show(w):
    _write_note(w)
    return _mort_sees(w, "note show"), "Wiremort: %s\r\nTo: all %s\r\n%s\r\n" % (TEXT, TEXT, TEXT)


# --- descriptions (act_info.c show_char_to_char_1 426-428, do_description
#     2484-2486) ---------------------------------------------------------------


def description_in_look(w):
    w.mort.interpret("description " + TEXT)
    return _imp_sees(w, "look wiremort"), "%s\r\n" % TEXT


def description_command(w):
    return _mort_sees(w, "description " + TEXT), "Your description is:\r\n%s\r\n" % TEXT


def description_line_removed(w):
    w.mort.interpret("description " + TEXT)
    w.mort.interpret("description +second line")
    return _mort_sees(w, "description -"), "Your description is:\r\n%s\r\n" % TEXT


# --- smote (act_wiz.c do_smote 368, 378, 432) --------------------------------


def smote_own_line(w):
    return _imp_sees(w, "smote Wireimp waves " + TEXT), "Wireimp waves %s\r\n" % TEXT


def smote_listener(w):
    return _mort_hears(w, "smote Wireimp waves " + TEXT), "Wireimp waves %s\r\n" % TEXT


def smote_named_listener(w):
    return _mort_hears(w, "smote Wireimp pokes Wiremort " + TEXT), "Wireimp pokes you %s\r\n" % TEXT


# --- the logged line and snoop (interp.c 442-452) ---------------------------


def wiznet_log_line(w):
    w.imp.interpret("wiznet on")
    w.imp.interpret("wiznet secure")
    w.imp.interpret("log wiremort")
    return _imp_hears(w, "say " + TEXT), "Log Wiremort: say %s\r\n" % TEXT


def snoop_line(w):
    w.imp.interpret("snoop wiremort")
    return _imp_hears(w, "say " + TEXT), "% say " + TEXT + "\r\n"


# --- force and order (act_wiz.c do_force 4112; act_comm.c do_order 1678) ----


def force_line(w):
    return _mort_hears(w, "force wiremort say " + TEXT), "Wireimp forces you to 'say %s'.\r\n" % TEXT


def order_line(w):
    w.mort.master = w.imp.instance_id
    w.mort.affected_by |= AffectFlag.CHARM
    return _mort_hears(w, "order wiremort say " + TEXT), "Wireimp orders you to 'say %s'.\r\n" % TEXT


# --- aliases (alias.c do_alias 139-140, 162-163, 188, 203) ------------------


def alias_set(w):
    return _mort_sees(w, "alias foo " + TEXT), "foo is now aliased to '%s'.\r\n" % TEXT


def alias_reset(w):
    w.mort.interpret("alias foo bar")
    return _mort_sees(w, "alias foo " + TEXT), "foo is now realiased to '%s'.\r\n" % TEXT


def alias_shown(w):
    w.mort.interpret("alias foo " + TEXT)
    return _mort_sees(w, "alias foo"), "foo aliases to '%s'.\r\n" % TEXT


def alias_list(w):
    w.mort.interpret("alias foo " + TEXT)
    return _mort_sees(w, "alias"), "    foo:  %s\r\n" % TEXT


def alias_word(w):
    return _mort_sees(w, "alias ]]b[[ say"), "]]b[[ is now aliased to 'say'.\r\n"


# --- echoes (act_wiz.c do_echo 670-671, do_recho 698-699, do_zecho 724-725,
#     do_pecho 751-756) --------------------------------------------------------


def echo_listener(w):
    return _mort_hears(w, "echo " + TEXT), "%s\r\n" % TEXT


def echo_own_line(w):
    return _imp_sees(w, "echo " + TEXT), "local> %s\r\n" % TEXT


def gecho_own_line(w):
    return _imp_sees(w, "gecho " + TEXT), "global> %s\r\n" % TEXT


def zecho_own_line(w):
    return _imp_sees(w, "zecho " + TEXT), "zone> %s\r\n" % TEXT


def pecho_listener(w):
    return _mort_hears(w, "pecho wiremort " + TEXT), "%s\r\n" % TEXT


def pecho_own_line(w):
    return _imp_sees(w, "pecho wiremort " + TEXT), "personal> %s\r\n" % TEXT


# --- poofin and poofout (act_wiz.c do_bamfin 446, 460; do_bamfout 476, 490) --


def poofin_now(w):
    return _imp_sees(w, "poofin Wireimp " + TEXT), "Your poofin is now Wireimp %s\r\n" % TEXT


def poofin_shown(w):
    w.imp.interpret("poofin Wireimp " + TEXT)
    return _imp_sees(w, "poofin"), "Your poofin is Wireimp %s\r\n" % TEXT


def poofout_now(w):
    return _imp_sees(w, "poofout Wireimp " + TEXT), "Your poofout is now Wireimp %s\r\n" % TEXT


def poofout_shown(w):
    w.imp.interpret("poofout Wireimp " + TEXT)
    return _imp_sees(w, "poofout"), "Your poofout is Wireimp %s\r\n" % TEXT


# --- string text in the room look (act_wiz.c do_string; act_info.c
#     show_char_to_char_0 265-401, show_char_to_char_1 412-459,
#     format_obj_to_char 87-117, do_look 1117-1177) ----------------------------


def string_mob_long(w):
    w.imp.interpret("string mob wiremob long " + TEXT)
    return _mort_sees(w, "look"), "%s\r\n" % TEXT


def string_mob_short_in_the_room(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.mob.position = merc.POS_RESTING  # not its start position: the short shows
    return _mort_sees(w, "look"), "A ]]b[[ c is resting here.\r\n"


def string_mob_short_in_look(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    return _mort_sees(w, "look wiremob"), "A ]]b[[ c is in excellent condition.\r\n"


def string_mob_description(w):
    w.imp.interpret("string mob wiremob desc " + TEXT)
    return _mort_sees(w, "look wiremob"), TEXT + "The rabbit is in excellent condition.\r\n"


def string_obj_long_in_the_room(w):
    w.imp.interpret("string obj wireitem long " + TEXT)
    return _mort_sees(w, "look"), "%s\r\n" % TEXT


def string_obj_short_in_inventory(w):
    w.imp.interpret("string obj wireitem short " + TEXT)
    w.mort.interpret("get wireitem")
    return _mort_sees(w, "inventory"), "%s\r\n" % TEXT


def string_obj_long_in_look(w):
    w.imp.interpret("string obj wireitem long " + TEXT)
    return _mort_sees(w, "look wireitem"), "%s\r\n" % TEXT


def string_obj_extra_description(w):
    w.imp.interpret("string obj wireitem ed wirekey " + TEXT)
    return _mort_sees(w, "look wirekey"), "%s\r\n" % TEXT


def string_obj_short_on_furniture(w):
    w.imp.interpret("string obj wireitem short " + TEXT)
    w.item.value[2] = FurnitureFlag.SIT_ON
    w.mort.on = w.item.instance_id
    w.mort.position = merc.POS_SITTING
    return _imp_sees(w, "look"), "Wiremort is sitting on %s.\r\n" % TEXT


def look_count_keyword(w):
    w.item.name = "wireitem ]]b[["
    return _mort_sees(w, "look 2.]]b[["), "You only see one ]]b[[ here.\r\n"


# --- act's $n, $N, $p and $P (comm.c act_new: PERS and the object's short
#     description, copied as they are) ----------------------------------------


def act_p_own_line(w):
    w.imp.interpret("string obj wireitem short " + TEXT)
    w.imp.interpret("get wireitem")
    return _imp_sees(w, "drop wireitem"), "You drop %s.\r\n" % TEXT


def act_p_watcher(w):
    w.imp.interpret("string obj wireitem short " + TEXT)
    w.imp.interpret("get wireitem")
    return _mort_hears(w, "drop wireitem"), "Wireimp drops %s.\r\n" % TEXT


def act_n_watcher(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.d_mort.send_buffer = ""
    w.mob.interpret("say hello")
    return w.d_mort.send_buffer, "A ]]b[[ c says 'hello'\r\n"


def act_N_own_line(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.imp.interpret("get wireitem")
    return _imp_sees(w, "give wireitem wiremob"), "You give a long sword to %s.\r\n" % TEXT


# --- string text in the immortal tools, the shops and the spells (sites
#     the backlog missed: stock copies each name and description as it is) ---


def _listen(w, flag):
    """The temple implementor turns wiznet on, and one channel."""
    w.wiz.interpret("wiznet on")
    w.wiz.interpret("wiznet " + flag)
    w.d_wiz.send_buffer = ""


def _wiz_hears(w, who, command):
    w.d_wiz.send_buffer = ""
    who.interpret(command)
    return w.d_wiz.send_buffer


def _give_to_mob(w):
    w.imp.interpret("get wireitem")
    w.imp.interpret("give wireitem wiremob")


def group_leader(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.mort.leader = w.mob.instance_id
    return _mort_sees(w, "group"), "%s's group:\r\n" % TEXT


def group_member(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.mort.leader = w.mob.instance_id
    return _mort_sees(w, "group"), "Mob] %-16s " % "A ]]b[[ c"


def owhere_in_a_room(w):
    w.imp.interpret("string obj wireitem short " + TEXT)
    return _imp_sees(w, "owhere wireitem"), "1) %s is in Entrance to Mud School" % TEXT


def owhere_carried(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    _give_to_mob(w)
    return _imp_sees(w, "owhere wireitem"), "1) a long sword is carried by %s " % TEXT


def where_a_name(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    return _mort_sees(w, "where wiremob"), "%-28s Entrance to Mud School\r\n" % TEXT


def scan_here(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    return _mort_sees(w, "scan"), "%s, right here.\r\n" % TEXT


def tell_kept_from_a_switched_mob(w):
    """A mob has COMM_NOTELL (db.c create_mobile); an immortal switched
    into one has the immortal's comm flags (act_wiz.c do_switch)."""
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.mort.interpret("afk")
    w.imp.interpret("switch wiremob")
    try:
        w.mob.interpret("tell wiremort hello")
    finally:
        w.mob.interpret("return")
    w.mort.interpret("afk")
    return _mort_sees(w, "replay"), "A ]]b[[ c tells you 'hello'\r\n"


def mstat_name(w):
    w.imp.interpret("string mob wiremob name wiremob " + TEXT)
    return _imp_sees(w, "stat mob wiremob"), "Name: wiremob %s\r\n" % TEXT


def mstat_descriptions(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.imp.interpret("string mob wiremob long " + TEXT)
    return _imp_sees(w, "stat mob wiremob"), "Short description: %s\r\nLong  description: %s\r\n" % (TEXT, TEXT)


def mstat_master(w):
    w.imp.interpret("string mob wiremob name wiremob " + TEXT)
    w.mort.master = w.mob.instance_id
    return _imp_sees(w, "stat char wiremort"), "Master: wiremob %s  Leader:" % TEXT


def mstat_fighting(w):
    w.imp.interpret("string mob wiremob name wiremob " + TEXT)
    w.mort.fighting = w.mob
    try:
        return _imp_sees(w, "stat char wiremort"), "Fighting: wiremob %s\r\n" % TEXT
    finally:
        w.mort.fighting = None


def ostat_name(w):
    w.imp.interpret("string obj wireitem name wireitem " + TEXT)
    return _imp_sees(w, "stat obj wireitem"), "Name(s): wireitem %s\r\n" % TEXT


def ostat_descriptions(w):
    w.imp.interpret("string obj wireitem short " + TEXT)
    w.imp.interpret("string obj wireitem long " + TEXT)
    return _imp_sees(w, "stat obj wireitem"), "Short description: %s\r\nLong description: %s\r\n" % (TEXT, TEXT)


def ostat_in_object(w):
    bag = spawn_item(BAG, w.imp.in_room)
    try:
        bag.name = "wirebag"
        w.imp.interpret("string obj wirebag short " + TEXT)
        w.imp.interpret("get wireitem")
        w.imp.interpret("put wireitem wirebag")
        return _imp_sees(w, "stat obj wireitem"), "In object: %s  Carried by:" % TEXT
    finally:
        # The sword inside goes with the bag; the fixture skips a gone id.
        if bag.instance_id in instance.items:
            bag.extract()


def ostat_carried_by(w):
    w.imp.interpret("string mob wiremob name wiremob " + TEXT)
    _give_to_mob(w)
    return _imp_sees(w, "stat obj wireitem"), "Carried by: wiremob %s  Wear_loc" % TEXT


def ostat_keywords(w):
    w.imp.interpret("string obj wireitem ed ]]k[[ some text")
    return _imp_sees(w, "stat obj wireitem"), "Extra description keywords: ']]k[['\r\n"


def mwhere_a_name(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    return _imp_sees(w, "mwhere wiremob"), "%-28s " % TEXT


def mwhere_switched(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.imp.interpret("switch wiremob")
    try:
        return _wiz_hears(w, w.wiz, "mwhere"), "Wireimp (in the body of %s) is in" % TEXT
    finally:
        w.mob.interpret("return")


def clone_wiznet(w):
    _listen(w, "load")
    w.imp.interpret("string mob wiremob short " + TEXT)
    before = set(instance.characters)
    try:
        return _wiz_hears(w, w.imp, "clone mob wiremob"), "Wireimp clones %s.\r\n" % TEXT
    finally:
        for char_id in set(instance.characters) - before:
            clone = instance.characters[char_id]
            if clone is not w.mob and clone.is_npc():
                clone.extract(True)


def switch_wiznet(w):
    _listen(w, "switches")
    w.imp.interpret("string mob wiremob short " + TEXT)
    try:
        return _wiz_hears(w, w.imp, "switch wiremob"), "Wireimp switches into %s\r\n" % TEXT
    finally:
        w.mob.interpret("return")


def return_wiznet(w):
    _listen(w, "switches")
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.imp.interpret("switch wiremob")
    return _wiz_hears(w, w.mob, "return"), "Wireimp returns from %s.\r\n" % TEXT


def restore_wiznet(w):
    _listen(w, "restore")
    w.imp.interpret("string mob wiremob short " + TEXT)
    return _wiz_hears(w, w.imp, "restore wiremob"), "Wireimp restored %s\r\n" % TEXT


def snoop_wiznet(w):
    """act_wiz.c 2169-2170 names the victim's short description when the
    snooper is a mob (an immortal switched into one)."""
    _listen(w, "snoops")
    w.imp.interpret("string char wiremort short " + TEXT)
    w.imp.interpret("switch wiremob")
    try:
        return _wiz_hears(w, w.mob, "snoop wiremort"), "starts snooping on %s\r\n" % TEXT
    finally:
        w.d_mort.snoop_by = None
        w.mob.interpret("return")


def death_wiznet(w):
    _listen(w, "mobdeaths")
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.d_wiz.send_buffer = ""
    before = set(instance.items)
    try:
        fight.damage(w.imp, w.mob, 1000, "bash", merc.DAM_BASH, False)
        return w.d_wiz.send_buffer, "A ]]b[[ c got toasted by Wireimp at Entrance to Mud School"
    finally:
        # The kill makes a corpse (fight.c raw_kill, make_corpse).
        for item_id in set(instance.items) - before:
            if item_id in instance.items:
                instance.items[item_id].extract()


def shop_list(w, monkeypatch):
    monkeypatch.setattr(handler_game.time_info, "hour", 12)
    keeper = spawn_mob(ESME, w.mort.in_room)
    try:
        w.imp.interpret("string obj wireitem short " + TEXT)
        w.item.environment.get(w.item)
        keeper.put(w.item)
        return _mort_sees(w, "list"), "] %s\r\n" % TEXT
    finally:
        # The fixture extracts the sword by id; the keeper's stock goes with
        # the keeper.
        if keeper.instance_id in instance.characters:
            keeper.extract(True)


def pet_shop_list(w):
    pet = spawn_mob(EAGLE, handler_room.get_room_by_vnum(PET_SHOP + 1))
    try:
        pet.name = "wirepet"
        w.imp.interpret("string mob wirepet short " + TEXT)
        w.mort.in_room.get(w.mort)
        handler_room.get_room_by_vnum(PET_SHOP).put(w.mort)
        return _mort_sees(w, "list"), "- %s\r\n" % TEXT
    finally:
        if pet.instance_id in instance.characters:
            pet.extract(True)


def jukebox_list(w):
    juke = spawn_item(JUKEBOX, w.mort.in_room)
    try:
        juke.name = "wirejuke"
        w.imp.interpret("string obj wirejuke short " + TEXT)
        return _mort_sees(w, "play list"), "A ]]b[[ c has the following songs available:\r\n"
    finally:
        if juke.instance_id in instance.items:
            juke.extract()


def identify_name(w):
    w.imp.interpret("string obj wireitem name wireitem " + TEXT)
    w.imp.interpret("get wireitem")
    w.imp.learned["identify"] = 100
    return _imp_sees(w, "cast identify wireitem"), "Object 'wireitem %s' is type" % TEXT


def locate_object_carrier(w):
    w.imp.interpret("string mob wiremob short " + TEXT)
    _give_to_mob(w)
    w.imp.learned["locate object"] = 100
    return _imp_sees(w, "cast 'locate object' wireitem"), "One is carried by %s\r\n" % TEXT


def fighting_target_in_the_room(w):
    """act_info.c show_char_to_char_0 391-392: PERS(victim->fighting, ch)
    in the "is here, fighting" line."""
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.mort.fighting = w.mob
    w.mort.position = merc.POS_FIGHTING
    try:
        return _imp_sees(w, "look"), "Wiremort is here, fighting %s.\r\n" % TEXT
    finally:
        w.mort.fighting = None
        w.mort.position = merc.POS_STANDING


def owhere_somewhere(w):
    """act_wiz.c do_owhere 1909: an object in no room and no holder."""
    w.imp.interpret("string obj wireitem short " + TEXT)
    room = w.item.environment
    room.get(w.item)
    try:
        return _imp_sees(w, "owhere wireitem"), "1) %s is somewhere\r\n" % TEXT
    finally:
        room.put(w.item)


def tell_kept_link_dead(w):
    """act_comm.c do_tell 855-858: a tell to a player with no link is kept,
    with the teller's name (a switched mob's short description)."""
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.imp.interpret("switch wiremob")
    d = w.mort.desc
    w.mort.desc = None
    try:
        w.mob.interpret("tell wiremort hello")
    finally:
        w.mort.desc = d
        w.mob.interpret("return")
    return _mort_sees(w, "replay"), "A ]]b[[ c tells you 'hello'\r\n"


def reply_kept_afk(w):
    """act_comm.c do_reply 958: a reply to an AFK player is kept."""
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.mort.interpret("afk")
    w.imp.interpret("switch wiremob")
    w.mob.reply = w.mort
    try:
        w.mob.interpret("reply hello")
    finally:
        w.mob.interpret("return")
    w.mort.interpret("afk")
    return _mort_sees(w, "replay"), "A ]]b[[ c tells you 'hello'\r\n"


def reply_kept_link_dead(w):
    """act_comm.c do_reply 920-923: a reply to a player with no link is
    kept."""
    w.imp.interpret("string mob wiremob short " + TEXT)
    w.imp.interpret("switch wiremob")
    w.mob.reply = w.mort
    d = w.mort.desc
    w.mort.desc = None
    try:
        w.mob.interpret("reply hello")
    finally:
        w.mort.desc = d
        w.mob.interpret("return")
    return _mort_sees(w, "replay"), "A ]]b[[ c tells you 'hello'\r\n"


def act_d_container(w):
    """comm.c act_new 2533-2541: $d is one_argument(arg2), the first word
    of a container's name (which `string` can set), copied as it is."""
    bag = spawn_item(BAG, w.mort.in_room)
    try:
        bag.name = "]]b[[ wirebag"
        bag.value[1] = ContainerFlag.CLOSED
        w.mort.interpret("get wireitem")
        return _mort_sees(w, "put wireitem wirebag"), "The ]]b[[ is closed.\r\n"
    finally:
        if bag.instance_id in instance.items:
            bag.extract()


def rstat_characters(w):
    """act_wiz.c do_rstat 1158-1170: the first word of each character's
    name in the room, copied as it is."""
    w.mob.name = "]]n[[ wiremob"
    return _imp_sees(w, "stat room"), " ]]n[["


def rstat_objects(w):
    """act_wiz.c do_rstat 1171-1177: the first word of each object's name
    in the room, copied as it is."""
    w.item.name = "]]o[[ wireitem"
    return _imp_sees(w, "stat room"), " ]]o[["


def snoop_o_rama_switched(w):
    """comm.c process_output 1290-1296: the snooper gets d->character's
    name, which is the mob's while an immortal is switched into it."""
    w.mob.name = "]]n[[ wiremob"
    w.imp.interpret("switch wiremob")
    d = w.d_imp
    try:
        d.snoop_by = w.d_wiz
        w.mob.send("hello\n")
        w.d_wiz.send_buffer = ""
        d.fcommand = True
        comm.process_output(d)
        return w.d_wiz.send_buffer, "]]n[[ wiremob> "
    finally:
        d.snoop_by = None
        w.mob.interpret("return")


def score_switched(w):
    """act_info.c do_score 1405-1411: "You are %s%s" names ch->name as it
    is. Switched into a mob, ch is the mob, and `string` can set its name."""
    w.mob.name = "]]n[[ wiremob"
    w.imp.interpret("switch wiremob")
    try:
        return wire_text(w.d_imp, w.mob, "score"), "You are ]]n[[ wiremob, level "
    finally:
        w.mob.interpret("return")


# --- ban sites (ban.c ban_site 205-218, 284; do_allow 297) ------------------


def ban_set(w):
    return _imp_sees(w, "ban x]]y[[z all"), "x]]y[[z has been banned.\r\n"


def ban_list(w):
    w.imp.interpret("ban x]]y[[z all")
    return _imp_sees(w, "ban"), "%-12s    %-3d  %-7s  %s\r\n" % ("x]]y[[z", 60, "all", "temp")


def ban_lifted(w):
    w.imp.interpret("ban x]]y[[z all")
    return _imp_sees(w, "allow x]]y[[z"), "Ban on x]]y[[z lifted.\r\n"


# --- the port's own invalid-command line (settings.DETAILED_INVALID_COMMANDS,
#     a port extra, off by default) ---------------------------------------------


def detailed_invalid_command(w):
    settings.DETAILED_INVALID_COMMANDS = True
    return _mort_sees(w, "x]]y"), "Huh? 'x]]y' is not a valid command.\r\n"


PATHS = [
    title_in_who,
    title_in_whois,
    title_in_score,
    title_in_the_room,
    prompt_text,
    prompt_set,
    prefix_after_the_prompt,
    prefix_after_the_default_prompt,
    prefix_set,
    prefix_changed,
    note_read_subject,
    note_read_to,
    note_read_text,
    note_list,
    note_show,
    description_in_look,
    description_command,
    description_line_removed,
    smote_own_line,
    smote_listener,
    smote_named_listener,
    wiznet_log_line,
    snoop_line,
    force_line,
    order_line,
    alias_set,
    alias_reset,
    alias_shown,
    alias_list,
    alias_word,
    echo_listener,
    echo_own_line,
    gecho_own_line,
    zecho_own_line,
    pecho_listener,
    pecho_own_line,
    poofin_now,
    poofin_shown,
    poofout_now,
    poofout_shown,
    string_mob_long,
    string_mob_short_in_the_room,
    string_mob_short_in_look,
    string_mob_description,
    string_obj_long_in_the_room,
    string_obj_short_in_inventory,
    string_obj_long_in_look,
    string_obj_extra_description,
    string_obj_short_on_furniture,
    look_count_keyword,
    act_p_own_line,
    act_p_watcher,
    act_n_watcher,
    act_N_own_line,
    ban_set,
    ban_list,
    ban_lifted,
    detailed_invalid_command,
    group_leader,
    group_member,
    owhere_in_a_room,
    owhere_carried,
    where_a_name,
    scan_here,
    tell_kept_from_a_switched_mob,
    mstat_name,
    mstat_descriptions,
    mstat_master,
    mstat_fighting,
    ostat_name,
    ostat_descriptions,
    ostat_in_object,
    ostat_carried_by,
    ostat_keywords,
    mwhere_a_name,
    mwhere_switched,
    clone_wiznet,
    switch_wiznet,
    return_wiznet,
    restore_wiznet,
    snoop_wiznet,
    death_wiznet,
    shop_list,
    pet_shop_list,
    jukebox_list,
    identify_name,
    locate_object_carrier,
    fighting_target_in_the_room,
    owhere_somewhere,
    tell_kept_link_dead,
    reply_kept_afk,
    reply_kept_link_dead,
    act_d_container,
    rstat_characters,
    rstat_objects,
    snoop_o_rama_switched,
    score_switched,
]


def _run(path, w, monkeypatch):
    if path is shop_list:
        return path(w, monkeypatch)
    return path(w)


@pytest.mark.parametrize("path", PATHS, ids=[p.__name__ for p in PATHS])
def test_player_text_prints_as_typed(w, monkeypatch, path):
    """Colour codes off (the default, as stock): the doubled brackets the
    player typed reach the reader as two brackets each."""
    monkeypatch.setattr(settings, "COLOR_CODES", False)
    monkeypatch.setattr(settings, "DETAILED_INVALID_COMMANDS", settings.DETAILED_INVALID_COMMANDS)
    out, expected = _run(path, w, monkeypatch)
    assert expected in out, repr(out)


@pytest.mark.parametrize("path", PATHS, ids=[p.__name__ for p in PATHS])
def test_colour_codes_on_player_text_is_left_as_it_is(w, monkeypatch, path):
    """Colour codes on (the owner's toggle): terminal.as_typed returns the
    player's text as it is, so it reaches the colour pass unchanged, and
    each "[[" or "]]" in it reads as one bracket, as before this task."""
    monkeypatch.setattr(settings, "COLOR_CODES", True)
    monkeypatch.setattr(settings, "DETAILED_INVALID_COMMANDS", settings.DETAILED_INVALID_COMMANDS)
    out, expected = _run(path, w, monkeypatch)
    assert terminal.color_convert(expected, "pyom", "ansi") in out, repr(out)


def test_the_log_file_keeps_the_line_as_typed(w, monkeypatch, caplog):
    """interp.c 442-444: the logged line goes to wiznet (escaped for the
    colour pass) and to the server log, which has no colour pass: there it
    stays exactly as the player typed it."""
    monkeypatch.setattr(settings, "COLOR_CODES", False)
    w.imp.interpret("log wiremort")
    with caplog.at_level(logging.INFO):
        w.mort.interpret("say " + TEXT)
    assert "Log Wiremort: say %s" % TEXT in caplog.messages, caplog.messages


def test_as_typed_is_what_puts_the_text_back(monkeypatch):
    """The bug these tests pin: without as_typed, the colour pass reads the
    player's own "]]" and "[[" as the port's escapes."""
    monkeypatch.setattr(settings, "COLOR_CODES", False)
    assert terminal.color_convert(TEXT, "pyom", "ansi") == LOST
    assert terminal.color_convert(terminal.as_typed(TEXT), "pyom", "ansi") == TEXT
