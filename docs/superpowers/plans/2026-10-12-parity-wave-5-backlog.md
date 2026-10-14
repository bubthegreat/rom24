# Stock ROM Parity — Wave 5 Backlog

Items found during wave 4 (`docs/superpowers/plans/2026-10-12-parity-wave-4.md`) and left for wave 5. The behavioral authority is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the task that found it. The wave-4 differential sweeps (Tasks 9-17) add their DEFERRED items here.

## Robustness

4. **The prod log level is never applied** (owner; wave 4 final fix wave and its re-review; `src/rom24/__init__.py` 17).
   - The k8s ConfigMaps set `PYROM_LOG_LEVEL` (prod: WARNING). No code reads it. The code reads `ROM24_LOGGING_LEVEL`, and with that unset it logs at DEBUG. So every environment logs at DEBUG today.
   - Fix: read `PYROM_LOG_LEVEL` as a fallback for `ROM24_LOGGING_LEVEL`. This changes prod to WARNING and hides the wave-4 INFO repair lines, so the owner decides when. The k8s side is the owner's.
   - Not a parity item: stock writes its log to stderr only. Size: about 5 lines plus a test.
