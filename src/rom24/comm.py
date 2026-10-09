from collections import OrderedDict
from types import MethodType
import random
import time
import logging

logger = logging.getLogger(__name__)

from rom24 import ban
from rom24 import db
from rom24 import game_utils
from rom24 import handler_game
from rom24 import merc
from rom24 import nanny
from rom24 import handler_ch
from rom24 import interp
from rom24 import instance
from rom24 import boundary
from rom24 import lifecycle


done = False
shutdown_reason = None

APOLOGY = "Oops — something broke. It's been reported.\n"
LOGIN_REDACTED = "<login input redacted>"
ARGS_REDACTED = "<args redacted>"


def process_input():
    # Stock's game_loop walks descriptor_list with an explicit d_next
    # pointer so close_socket (which removes its descriptor from the list)
    # mid-pass can't skip the next one. We iterate a snapshot instead, and
    # skip any descriptor this same pass already closed or removed -
    # equivalent coverage without needing a lookahead pointer.
    for d in list(merc.descriptor_list):
        if not d.active or d not in merc.descriptor_list:
            continue
        # Stock clears fcommand for every descriptor at the start of each
        # input pass; _process_descriptor sets it again for a line read now.
        d.fcommand = False
        if d.cmd_ready and d.connected:
            # Stock comm.c:737-738: `if (d->character != NULL)
            # d->character->timer = 0;` -- reset as soon as input arrives,
            # at ANY connection state, not only CON_PLAYING. A
            # nanny.CharDummy (password/authenticator/break-connect
            # prompt) has no timer field to reset.
            if d.character is not None and hasattr(d.character, "timer"):
                d.character.timer = 0
            _process_descriptor(d)


def stop_idling(ch):
    """Stock comm.c stop_idling (2315-2330): a playing character that idled
    into limbo (update.c char_update) goes back to was_in_room."""
    desc = getattr(ch, "desc", None)
    was_in_room = getattr(ch, "was_in_room", None)
    if (
        ch is None
        or desc is None
        or not desc.is_connected(nanny.con_playing)
        or was_in_room is None
        or ch.in_room is None
        or ch.in_room.vnum != merc.ROOM_VNUM_LIMBO
    ):
        return
    ch.timer = 0
    ch.in_room.get(ch)
    was_in_room.put(ch)
    ch.was_in_room = None
    handler_game.act("$n has returned from the void.", ch, None, None, merc.TO_ROOM)


def _process_descriptor(d):
    """Run one queued input line. A failure reaches only this descriptor."""
    head = d.command_list[0] if d.command_list else None
    queued = len(d.command_list)
    playing = d.is_connected(nanny.con_playing)
    ch = room = None
    if playing:
        try:
            ch = handler_ch.CH(d)
            room = ch.in_room.vnum if ch and ch.in_room else None
            cmd = _posted_cmd(ch, head)
        except Exception:  # noqa: BLE001 - report context must never stop the command
            logger.warning("Could not gather report context for a command.", exc_info=True)
            ch = room = None
            cmd = _redacted(head)  # no character, so no alias: cannot rule out a secret
    else:
        cmd = LOGIN_REDACTED  # never post login input (passwords)
    # Stock sets d->fcommand for every line read, so the next output pass
    # runs process_output (and the prompt) even when the line printed
    # nothing (a blank line, or `q` at the pager). miniboa's poll only
    # writes to a client with send_pending set.
    d.fcommand = True
    d.send_pending = True
    paging = _paging(d)
    with boundary.guard("command", ch=ch, cmd=cmd, room=room, trips=False) as g:
        # Stock comm.c game_loop (763): stop_idling(d->character) for every
        # line read, before the pager, the interpreter or the nanny.
        stop_idling(d.character)
        # Stock game_loop: while paged text is waiting, the line goes to the
        # pager (show_string), not to the interpreter or nanny.
        if paging:
            show_string(d, d.get_command())
        else:
            d.connected()
        if d.is_connected(nanny.con_playing):
            # Stock comm.c game_loop: d->character->timer = 0, not CH(d).
            # While switched, d->character is the controlled mob; CH(d)
            # would reset the original immortal's timer instead, leaving
            # the puppeted mob free to idle out.
            if d.character:
                d.character.timer = 0
    if g.failed:
        if paging:
            # Drop the page that broke the pager, or every later line would
            # go to show_string again, raise again and report again.
            d.showstr_point = None
        # Some states (e.g. con_read_motd) raise before they consume the line.
        # Drop it, or it would fail again on every loop iteration. The length
        # check matters: CPython shares one object per one-character string,
        # so an identical next line ("n", "n") would also pass the `is` check.
        if (
            d.command_list
            and len(d.command_list) == queued
            and d.command_list[0] is head
        ):
            d.command_list.pop(0)
            d.cmd_ready = bool(d.command_list)
        d.send(APOLOGY)


def _command_log_level(ch, line):
    """The log level of the command `line` runs, resolved as interpret does:
    the character's alias for the first word, then prefix lookup in cmd_table."""
    _, word = game_utils.read_word(line)
    aliases = getattr(ch, "alias", None)
    if aliases and word in aliases:
        _, word = game_utils.read_word(aliases[word])
    cmd = interp.find_command(word, ch.trust)
    return getattr(cmd, "log", None)


def _posted_cmd(ch, line):
    """The input line as it may be posted to Discord. A LOG_NEVER command
    (password, authenticator) keeps only its first word."""
    if not line or not line.strip():
        return line
    try:
        if _command_log_level(ch, line) != merc.LOG_NEVER:
            return line
    except Exception:  # noqa: BLE001 - redaction must never break command processing
        logger.warning("Could not resolve a command for redaction; redacting it.", exc_info=True)
    return _redacted(line)


def _redacted(line):
    """First word of `line`, then ARGS_REDACTED."""
    words = (line or "").split(None, 1)
    return "%s %s" % (words[0], ARGS_REDACTED) if words else ARGS_REDACTED


def check_breaker():
    """Halt the loop if errors are arriving fast enough to mean a hot loop."""
    global done, shutdown_reason
    if boundary.breaker.tripped and not done:
        shutdown_reason = "halt: more than %d errors in %d s" % (
            boundary.HALT_ERRORS,
            boundary.HALT_WINDOW,
        )
        logger.critical("Circuit breaker tripped (%s); halting.", shutdown_reason)
        done = True


def set_connected(self, state):
    self.connected = MethodType(state, self)


def is_connected(self, state):
    return self.connected == MethodType(state, self)


def process_output(self):
    # Stock uses TWO different characters here: ch = d->character for the
    # battle prompt and bust_a_prompt (the body actually fighting, with the
    # live desc bust_a_prompt needs for send_ga()); ch = d->original ?
    # d->original : d->character only for the surrounding comm settings
    # (COMPACT/PROMPT). The port used CH(self) (the original, while
    # switched) everywhere, so bust_a_prompt(ch) crashed on
    # ch.desc.send_ga() -- the original has no desc while switched.
    body = self.character
    ch = handler_ch.CH(self)
    # Stock runs this for a descriptor with output waiting or a line read
    # this pass (d->fcommand). Test stand-ins may lack the flag.
    prompt_due = self.send_buffer or getattr(self, "fcommand", False)
    # A broken prompt reaches only this player; their queued output still goes out.
    with boundary.guard("output", ch=ch, trips=False):
        # Stock process_output: while paged text is waiting, this line
        # replaces the battle prompt, the blank line and the prompt.
        # "[[" and "]]" are the color-code escapes for "[" and "]"; a bare
        # "[H" would turn into the cursor-home code.
        # Stock process_output (comm.c:1224, 1226): both branches are
        # guarded by `!merc_down` -- no paging prompt and no battle
        # prompt once the mud is rebooting.
        if not done and _paging(self) and prompt_due:
            self.send("[[Hit Return to continue]]\n")
        elif not done and body and self.is_connected(nanny.con_playing) and prompt_due:
            # /* battle prompt */
            if body.fighting:
                victim = body.fighting
                if victim and body.can_see(victim):
                    if victim.max_hit > 0:
                        # victim.hit can be negative (mortally wounded);
                        # c_div truncates toward zero like stock's `/`
                        # instead of floating-point/floor division.
                        percent = game_utils.c_div(victim.hit * 100, victim.max_hit)
                    else:
                        percent = -1
                    if percent >= 100:
                        wound = "is in excellent condition."
                    elif percent >= 90:
                        wound = "has a few scratches."
                    elif percent >= 75:
                        wound = "has some small wounds and bruises."
                    elif percent >= 50:
                        wound = "has quite a few wounds."
                    elif percent >= 30:
                        wound = "has some big nasty wounds and scratches."
                    elif percent >= 15:
                        wound = "looks pretty hurt."
                    elif percent >= 0:
                        wound = "is in awful condition."
                    else:
                        wound = "is bleeding to death."
                    # Stock comm.c: a plain ternary, not a second can_see
                    # check. The outer `body.can_see(victim)` gate already
                    # decided visibility; can_see's sneak/hide branches roll
                    # randomly, so calling it again here (via state_checks.PERS)
                    # could disagree with the gate and show "someone" even
                    # though the gate just confirmed victim is visible.
                    subject = victim.short_descr if victim.is_npc() else victim.name
                    wound = "%s %s \n" % (subject, wound)
                    wound = wound.capitalize()
                    body.send(wound)
            if not ch.comm.is_set(merc.COMM_COMPACT):
                self.send("\n")
            if ch.comm.is_set(merc.COMM_PROMPT):
                bust_a_prompt(body)
    self.miniboa_send()


def init_descriptor(d):
    d.set_connected = MethodType(set_connected, d)
    d.is_connected = MethodType(is_connected, d)
    d.set_connected(nanny.con_get_name)
    d.host = d.address

    # These must exist before ANY early return below. TelnetServer.poll()
    # (miniboa) already added this client to server.clients before calling
    # us (on_connect), so even a client we refuse here and never add to
    # merc.descriptor_list is polled again next pass: an inactive client
    # goes to on_disconnect -> comm.close_socket, which reads
    # d.character/d.original/d.snoop_by unconditionally. TelnetClient never
    # sets them itself. Leaving them unset past a BAN_ALL refusal's
    # `return` raised AttributeError in close_socket on the very next poll,
    # and boundary.guard reported every single banned connection attempt
    # to Discord.
    d.character = None
    d.original = None
    d.snoop_by = None
    d.showstr_point = None
    d.fcommand = False

    # Stock comm.c new_descriptor: a BAN_ALL site is refused before the
    # greeting is ever sent, and never joins descriptor_list.
    if ban.check_ban(d.host, ban.BAN_ALL):
        d.send("Your site has been banned from this mud.\n")
        # Flush right now: miniboa's poll() drops a deactivated client's
        # pending output instead of sending it (see close_socket), and
        # this descriptor never reaches the main loop that would normally
        # flush it. d.socket_send is still the raw TelnetClient method
        # here -- the process_output patch below hasn't run yet.
        d.socket_send()
        d.deactivate()
        return

    greeting = random.choice(merc.greeting_list)
    d.send(greeting.text)
    d.active = True
    d.close = d.deactivate
    # Gain control over process output without messing with miniboa.
    d.miniboa_send = d.socket_send
    d.socket_send = MethodType(process_output, d)
    # Stock new_descriptor: dnew->next = descriptor_list; descriptor_list =
    # dnew. Every walk of the list (input, output, reboot's saves, who, ...)
    # goes newest first.
    merc.descriptor_list.insert(0, d)
    d.request_terminal_type()
    d.request_naws()


# Check if already playing.
def check_playing(d, name):
    for dold in merc.descriptor_list:
        if (
            dold != d
            and dold.character
            # Stock skips a connection that has not proved the name yet.
            # The port's authenticator step is part of that proof.
            and not dold.is_connected(nanny.con_get_name)
            and not dold.is_connected(nanny.con_get_old_password)
            and not dold.is_connected(nanny.con_get_timecode)
            and name == (dold.original.name if dold.original else dold.character.name)
        ):
            d.send("That character is already playing.\n")
            d.send("Do you wish to connect anyway (Y/N)?")
            d.set_connected(nanny.con_break_connect)
            return True
    return False


# Look for link-dead player to reconnect.
def check_reconnect(d, name, fConn):
    # Stock comm.c check_reconnect walks char_list, which is built
    # newest-first: a new character links at the head, in CON_READ_MOTD
    # (comm.c:2074-2075: `ch->next = char_list; char_list = ch;`) or in
    # create_mobile (db.c:1737-1738). instance.players is insertion-
    # ordered (oldest-first), so walk it reversed to match.
    for ch in reversed(list(instance.players.values())):
        if (
            not ch.is_npc()
            and (not fConn or not ch.desc)
            and d.character.name == ch.name
        ):
            if not fConn:
                d.character.pwd = ch.pwd
                # The port's authenticator belongs to the password check.
                d.character.auth = ch.auth
            else:
                _free_unplaced_character(d.character)  # stock free_char
                d.character = ch
                ch.desc = d
                # Every nanny login path rebinds ch.send to the live
                # descriptor's send (nanny.py con_get_name/con_get_old_
                # password/con_get_timecode, save.py's loader). Without
                # this, a reconnect left ch.send pointing at the dead old
                # descriptor's send: "Reconnecting." and everything after
                # it went to a buffer nobody will ever flush.
                ch.send = d.send
                ch.timer = 0
                ch.send("Reconnecting. Type replay to see missed tells.\n")
                handler_game.act("$n has reconnected.", ch, None, None, merc.TO_ROOM)
                logger.info("%s@%s reconnected.", ch.name, d.host)
                handler_game.wiznet(
                    "$N groks the fullness of $S link.", ch, None, merc.WIZ_LINKS, 0, 0
                )
                d.set_connected(nanny.con_playing)
            return True
    return False


def _free_unplaced_character(ch):
    """Stock free_char (recycle.c) for a descriptor's character that never
    reached CON_PLAYING. A nanny.CharDummy (or None) holds nothing to free.

    Such a character is off the char_list (nanny takes it off right after
    loading it; con_read_motd puts it on), but it still holds its instance
    id in global_instances, and so do the items it carries. If this player
    quit and is relogging in without a reboot (Task 15 fix round 1),
    `ch._environment` still points at the room they were in before:
    `ch.in_room` resolves to a real, live Room, but this character's id was
    never added to that room's `inventory` (that only happens inside
    con_read_motd, which has not run yet). Living.extract()'s
    unconditional `self.in_room.get(self)` would raise KeyError there.
    Stock's free_char never touches a room at all (an unplaced character
    was never in one, in stock either) - it only frees the carried
    objects/affects and the struct itself. Mirror that: extract every
    carried item, remove the character from its room ONLY if it is really
    a member there, then unregister it.
    """
    if getattr(ch, "instance_id", None) not in instance.global_instances:
        return
    for item_id in ch.inventory[:]:
        item = instance.global_instances.get(item_id)
        if item is None:
            continue
        item.extract()

    room = ch.in_room
    if room is not None and ch.instance_id in room.inventory:
        room.get(ch)

    ch.instance_destructor()


def close_socket(d):
    """Stock close_socket. Safe to call twice on the same descriptor.

    Stock frees the descriptor at the end (free_descriptor), so it is never
    closed twice. The port can't free it: miniboa's poll() calls
    on_disconnect (this function) for every inactive client, including one
    game code already closed (con_break_connect, do_disconnect, quit). So
    this clears what free_descriptor would have wiped - the character,
    original and snoop links - and a second call finds nothing left to do.
    """
    try:
        # Stock flushes outbuf with write_to_descriptor before closing, so
        # anything queued right before a disconnect (deny, wizlock, quit,
        # ...) still reaches the client. The raw sender (not the patched
        # process_output) matches write_to_descriptor's no-prompt flush.
        # Test descriptor stand-ins may have neither attribute; skip the
        # flush then.
        if getattr(d, "send_buffer", "") and hasattr(d, "miniboa_send"):
            d.miniboa_send()

        if d.snoop_by is not None:
            d.snoop_by.send("Your victim has left the game.\n")
            d.snoop_by = None
        for other in merc.descriptor_list:
            if other.snoop_by is d:
                other.snoop_by = None

        ch = d.character
        if ch is not None:
            logger.info("Closing link to %s.", ch.name)
            if d.is_connected(nanny.con_playing):
                # The character stays in the world, link-dead. Clearing
                # ch.desc is what lets check_reconnect's `not ch.desc` match
                # them again later - without it, a real socket drop left
                # them unreconnectable and re-login created a second Pc (and
                # a second pet) while the first stayed in the world as a
                # ghost.
                #
                # Stock clears ch->desc after act/wiznet. The port unbinds
                # first, so a raise in act or wiznet cannot leave ch bound
                # to this dead descriptor (unlisted by the finally below):
                # check_reconnect would never match ch again, and relogin
                # would load a duplicate Pc. Nobody can see the difference:
                # act TO_ROOM never sends to ch, and wiznet skips ch.
                ch.desc = None
                # Stock send_to_char writes nothing while ch->desc is NULL.
                # Drop the binding to this descriptor's send, so Living.send
                # (a no-op) applies again; check_reconnect rebinds it.
                vars(ch).pop("send", None)
                # Stock: "cut down on wiznet spam when rebooting" -- skip
                # the link-death broadcast while merc_down (comm.done here)
                # is set, same as its `!merc_down` guard.
                if not done:
                    handler_game.act("$n has lost $s link.", ch, None, None, merc.TO_ROOM)
                    handler_game.wiznet(
                        "Net death has claimed $N.", ch, None, merc.WIZ_LINKS, 0, 0
                    )
            else:
                # Not playing yet (still in nanny): this login never
                # finished, so free the half-made character (stock
                # free_char). It is off the char list, but it still holds
                # its instance id, and so do the items it carries.
                # do_quit/do_purge already extract() before calling
                # close_socket, which clears d.character first (see
                # Living.extract), so ch is None by the time we get here for
                # those; this only fires for a genuine mid-login drop. Use
                # `original` over `character` if switched, as stock's
                # free_char(dclose->original ? ... : ...) does.
                _free_unplaced_character(d.original if d.original else ch)
            d.character = None
            d.original = None
    finally:
        # Even if a step above raised: a descriptor left listed would be a
        # ghost that check_playing still matches ("already playing").
        if d in merc.descriptor_list:
            merc.descriptor_list.remove(d)
        d.active = False
        # Stock frees the descriptor, paged text included.
        d.showstr_point = None


def _paging(d):
    """True while d has paged text waiting (stock: d->showstr_point).
    Test descriptor stand-ins may not have the field; they never page."""
    return getattr(d, "showstr_point", None) is not None


def page_to_char(txt, ch):
    """Stock page_to_char: send long text to ch one page at a time.

    The text waits on ch's descriptor (replacing any page still waiting
    there; empty text just ends the paging), and show_string sends the first
    page now. Each later input line goes to show_string too (see
    _process_descriptor): an empty line shows the next page, and anything
    else drops the rest. A character with no descriptor gets nothing, like
    send_to_char. With ch.lines == 0 (`scroll 0`) all of it goes at once.
    """
    d = ch.desc
    if txt is None or not d:
        return
    if ch.lines == 0:
        ch.send(txt)
        return
    d.showstr_point = txt
    show_string(d, "")


def show_string(d, input):
    r"""Stock show_string: the pager.

    Non-empty input drops the waiting text. Otherwise send the next
    d.character.lines lines and keep the rest; the paging ends once only
    whitespace is left. Stock keeps a head pointer only to free the buffer,
    so the port keeps just the unsent text in d.showstr_point.

    Stock text ends its lines with "\n\r" and counts each pair as one
    line. Port text ends them with "\n" alone, so each "\n" is one line.
    """
    _, arg = game_utils.read_word(input)
    if arg:
        d.showstr_point = None
        return

    show_lines = d.character.lines if d.character else 0
    text = d.showstr_point
    end = len(text)
    if show_lines > 0:
        end = 0
        for _ in range(show_lines):
            newline = text.find("\n", end)
            if newline == -1:
                end = len(text)
                break
            end = newline + 1
    d.send(text[:end])
    rest = text[end:]
    d.showstr_point = rest if rest.strip() else None


# * Bust a prompt (player settable prompt)
# * coded by Morgenes for Aldara Mud
def bust_a_prompt(ch):
    dir_name = ["N", "E", "S", "W", "U", "D"]
    room = ch.in_room
    doors = ""
    pstr = ch.prompt
    if not pstr:
        ch.send("<%dhp %dm %dmv> %s" % (ch.hit, ch.mana, ch.move, ch.prefix))
        return
    if ch.comm.is_set(merc.COMM_AFK):
        ch.send("<AFK> ")
        return
    replace = OrderedDict()
    found = False
    for door, pexit in enumerate(room.exit):
        if (
            pexit
            and (
                pexit.to_room
                and ch.can_see_room(pexit.to_room)
                or (
                    ch.is_affected(merc.AFF_INFRARED)
                    and not ch.is_affected(merc.AFF_BLIND)
                )
            )
            and not pexit.exit_info.is_set(merc.EX_CLOSED)
        ):
            found = True
            doors += dir_name[door]
    if not found:
        replace["%e"] = "none"
    else:
        replace["%e"] = doors
    replace["%c"] = "\n"
    replace["%h"] = "%s" % ch.hit
    replace["%H"] = "%s" % ch.max_hit
    replace["%m"] = "%d" % ch.mana
    replace["%M"] = "%d" % ch.max_mana
    replace["%v"] = "%d" % ch.move
    replace["%V"] = "%d" % ch.max_move
    replace["%x"] = "%d" % ch.exp
    replace["%X"] = "%d" % (
        0 if ch.is_npc() else (ch.level + 1) * ch.exp_per_level(ch.points) - ch.exp
    )
    replace["%g"] = "%ld" % ch.gold
    replace["%s"] = "%ld" % ch.silver
    if ch.level > 9:
        replace["%a"] = "%d" % ch.alignment
    else:
        replace["%a"] = (
            "%s" % "good" if ch.is_good() else "evil" if ch.is_evil() else "neutral"
        )

    if ch.in_room:
        if (not ch.is_npc() and ch.act.is_set(merc.PLR_HOLYLIGHT)) or (
            not ch.is_affected(merc.AFF_BLIND) and not ch.in_room.is_dark()
        ):
            replace["%r"] = ch.in_room.name
        else:
            replace["%r"] = "darkness"
    else:
        replace["%r"] = " "

    if ch.is_immortal() and ch.in_room:
        replace["%R"] = "%d" % ch.in_room.vnum
    else:
        replace["%R"] = " "

    if ch.is_immortal() and ch.in_room:
        replace["%z"] = "%s" % instance.area_templates[ch.in_room.area].name
    else:
        replace["%z"] = " "

    # replace['%%'] = '%'
    prompt = ch.prompt
    prompt = game_utils.mass_replace(prompt, replace)

    ch.send(prompt)
    # Stock: every CHAR_DATA has a prefix field (NULL unless set). `ch` can
    # now be a switched-into mob (process_output passes d->character), and
    # Npc never gets a `.prefix` attribute at all (only Pc.__init__ sets
    # one) -- do_switch doesn't copy it over the way it does prompt/comm/
    # lines, since stock's prefix lives on pcdata, not the shared struct.
    if getattr(ch, "prefix", None):
        ch.send(ch.prefix)

    ch.desc.send_ga()
    return


def tick_clock():
    """Refresh merc.current_time from the wall clock.

    Stock stamps `current_time` from gettimeofday() on every game-loop pass
    (comm.c game_loop_unix: `gettimeofday(&last_time, NULL); current_time =
    (time_t) last_time.tv_sec;`). game_loop() itself can't run under pytest
    (db.boot_db() is not idempotent), so this is pulled out as its own
    function: the loop calls it once per iteration, and tests call it (or
    set merc.current_time directly) without booting the game loop.
    """
    merc.current_time = int(time.time())
    return merc.current_time


def game_loop(server):
    from rom24.update import update_handler
    from rom24.pyom import startup_time

    # import sysutils
    global done, shutdown_reason

    # Stock main() stamps current_time before boot_db (comm.c: gettimeofday,
    # current_time = now_time.tv_sec, then boot_db). Boot reads the clock:
    # load_notes prunes expired notes against it.
    tick_clock()
    db.boot_db()

    boot_time = time.time()
    # boot_snapshot = sysutils.ResourceSnapshot()
    # logger.info(boot_snapshot.log_data())

    logger.info("Pyom database booted in %.3f seconds", (boot_time - startup_time))
    logger.info("Saving instances")
    instance.save()
    logger.info("Beginning server polling.")
    logger.info("Pyom is ready to rock on port %d", server.port)

    lifecycle.on_boot(
        lifecycle.marker_path(),
        port=server.port,
        area_count=len(instance.area_templates),
        boot_seconds=boot_time - startup_time,
    )

    while not done:
        with boundary.guard("game_loop"):
            tick_clock()
            server.poll()
            process_input()
            update_handler()
        check_breaker()

    lifecycle.on_shutdown(lifecycle.marker_path(), shutdown_reason or "game loop exited")
