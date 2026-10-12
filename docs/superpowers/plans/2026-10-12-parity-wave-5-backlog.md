# Stock ROM Parity — Wave 5 Backlog

Items found during wave 4 (`docs/superpowers/plans/2026-10-12-parity-wave-4.md`) and left for wave 5. The behavioral authority is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the task that found it. The wave-4 differential sweeps (Tasks 9-17) add their DEFERRED items here.

## Robustness

1. **`select()` fails once a file descriptor reaches 1024** (wave 4 Task 4 re-review; `src/rom24/miniboa/asyncio.py:329-333`).
   - `select.select` raises ValueError for any fd of 1024 or above. ValueError is not an OSError, so `except select.error` does not catch it. Every poll would then raise, and the boundary breaker would halt the server.
   - MAX_CONNECTIONS is 1000. That leaves about 23 fds for everything else: log files, pfile writes and the listener.
   - Stock ROM uses select too, but its FD_SETSIZE has the same 1024 limit, and it has no 1000-connection setting.
   - Fix: switch miniboa's poll to `selectors.DefaultSelector` (epoll on Linux). Or lower MAX_CONNECTIONS to leave headroom.
   - Size: about 40 lines in asyncio.py, plus a test that opens a socket on an fd above 1024 (raise RLIMIT_NOFILE in the test).

2. **Appending to a large send queue copies the whole queue** (wave 4 Task 4 round-2 re-review; `src/rom24/miniboa/telnet.py:225` `send()`).
   - `self.send_buffer += text` copies the whole pending string on every append. At 16 MB queued, one 300-byte message costs about 5 ms; building 16 MB from 300-byte messages costs about 127 s of CPU in total.
   - The queue grows that large only for a client that stops reading while game output (channels, other players) keeps arriving. Wave-4 backlog item 31 ruled "no output cap", so nothing bounds it.
   - Fix options: a list-of-chunks send buffer (changes the `send_buffer` str contract that `process_output` and tests use), or adopt stock's bound — write_to_buffer closes the socket with "Buffer overflow. Closing." once one pass's output reaches 32000 bytes (comm.c 1483-1495) — which would also revisit item 31.
   - Size: about 30 lines plus tests either way.
