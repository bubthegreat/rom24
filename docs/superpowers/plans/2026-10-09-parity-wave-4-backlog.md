# Stock ROM Parity — Wave 4 Backlog

Items found during the wave 3 audits (Tasks 6-18) and left for wave 4. The behavioral reference is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the audit that found it.

## Owner decisions

1. **Damage numbers in combat messages** (Task 6, fight.c `dam_message`).
   - `settings.SHOW_DAMAGE_NUMBERS` (settings.py:77) is True. So every damage line ends with ` (N)`, for example "Your slash hits the cityguard. (11)".
   - Stock `dam_message` (fight.c:1967-2079) never shows a number.
   - The toggle came from the original 2014 port (commit 0f6b0e2, "Added a toggle-feature to show damage numbers"). It is not one of the Global Constraints, so it is a divergence, but turning it off changes what every player sees.
   - Decide: keep the numbers, or set the default to False for stock text.
   - Size: one line in settings.py, plus any test that matches a damage line with its number.
