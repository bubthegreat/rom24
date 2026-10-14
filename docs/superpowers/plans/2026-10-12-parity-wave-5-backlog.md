# Stock ROM Parity — Wave 5 Backlog

Items found during wave 4 (`docs/superpowers/plans/2026-10-12-parity-wave-4.md`) and left for wave 5. The behavioral authority is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the task that found it. The wave-4 differential sweeps (Tasks 9-17) add their DEFERRED items here.

## Robustness

4. **The prod log level is never applied** (owner; wave 4 final fix wave and its re-review; `src/rom24/__init__.py` 17).
   - The k8s ConfigMaps set `PYROM_LOG_LEVEL` (prod: WARNING). No code reads it. The code reads `ROM24_LOGGING_LEVEL`, and with that unset it logs at DEBUG. So every environment logs at DEBUG today.
   - Fix: read `PYROM_LOG_LEVEL` as a fallback for `ROM24_LOGGING_LEVEL`. This changes prod to WARNING and hides the wave-4 INFO repair lines, so the owner decides when. The k8s side is the owner's.
   - Not a parity item: stock writes its log to stderr only. Size: about 5 lines plus a test.

## Text

1. **Doubled brackets in player text outside act's $t / $T still print as one** (wave 4 Task 12; `src/rom24/miniboa/terminal.py` `as_typed`, `src/rom24/miniboa/colors.py` `stock_text`).
   - **Background.** The port's own strings write a literal "[" or "]" as "[[" or "]]", and the colour pass reads those escapes as one bracket. Colour codes are off by default (`settings.COLOR_CODES`; Global Constraints "Colour codes", ruled 2026-10-13), so the pass now reads only those two escapes. Stock has no escapes: "]]" and "[[" that a player types print as two brackets.
   - **Fixed in Task 12.** Player text that goes into act as $t or $T (say, emote, pmote, tell, reply, yell, shout, gtell, immtalk, the channels' listener lines, poofin and poofout), the channels' "You <verb> '...'" lines, and the kept tells that `replay` shows all pass through `terminal.as_typed`, so they print as typed.
   - **Still open.** Other places where player-set text joins port text, and is sent with `send` or `page_to_char` or used as an act format, still lose a doubled bracket:
     - titles: `who`, `whois`, `score`, and the room look (`handler_ch.py` show_char_to_char_0, `buf += victim.title`, about line 305);
     - the prompt string (`comm.bust_a_prompt`);
     - note subjects and text (`note read`, `note list`);
     - a player's description (`look <player>`);
     - `smote` (`do_smote.py` lines 26, 39 and 70: the text goes out with `send`);
     - the wiznet "Log %s: %s" line (`handler_pc.py` about line 1090: the logged line is the act format) and snoop's "% <line>" (`handler_pc.py` 1094-1096);
     - `force` (`do_force.py` 36: "$n forces you to '%s'." puts the forced line into the act format);
     - the alias lines "<word> is now aliased to '...'" and "is now realiased to" (`do_alias.py` 59 and 65) and the alias list;
     - `echo` / `recho` / `zecho` / `gecho` / `pecho`, and `prefix`.
     - the "Your poofin is now ..." and "Your poofout is now ..." confirmations (`do_bamfin.py` 18 and 24, `do_bamfout.py` 18 and 24; only the act lines that show poofin/poofout to others are fixed);
     - `string` text an immortal sets on a mob or object (`do_string.py` 48 and 51 for mobs, 80 on for objects), shown in the room look.
   - No stock area text or help holds a doubled bracket (a scan of `src/areas` found none), so only player text is affected.
   - **Fix.** Wrap each such piece of player text in `terminal.as_typed` where it is formatted into port text. Each later sweep that shows a hunk for one of these paths fixes it as a DIVERGENCE. If the owner turns colour codes on, `as_typed` leaves text as it is, so nothing changes there.
   - Size: about 20 call sites, 1 line each, plus a test each. With colour codes on, none of these can send a line break or a cursor move: those codes are out of the active map (`colors.PLAYER_UNSAFE_CODES`, Task 12 fix round 1).
