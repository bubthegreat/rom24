# telnetlib3 Trial: Result

Date: 2026-12-11
Library: telnetlib3 5.0.3 (2026-11-17), Python 3.14.2
Status: Recommendation is not to adopt. The owner decides.

## What was tried

`telnetlib3.TelnetWriter.feed_byte` took the place of our telnet protocol code
in `src/rom24/miniboa/telnet.py`. It runs without an asyncio loop: a small
object with a `write` method stood in for its transport. The game loop, the
sockets and the line reader stayed ours. The trial code was never merged.

## Result against the four criteria

| Criterion | Result |
|---|---|
| 1. Login, echo-off, terminal type, window size | Works. One gap: if a client has not answered `WILL ECHO`, the library skips the next one, so a second password prompt sends no echo-off. |
| 2. Hostile-input limits still hold | No. See below. |
| 3. Sweeps match | Yes, for the four run: smoke, login_paths, connections, snoop_switch. The harness client answers no negotiation, so sweeps test little of this code. |
| 4. Less code | Yes: 59 lines added, 432 removed. It also adds two dependencies (telnetlib3, about 19,000 lines, and wcwidth). |

## Why criterion 2 fails

Both parsers got the same bytes. Times are the best of three runs, with other
jobs running on the machine, so read the ratio and not the exact value.

| Input | Ours | telnetlib3 |
|---|---|---|
| 99 KB of typed commands | 20 ms | 115 ms |
| 99 KB of option requests | 32 ms | 214 ms |
| 100 KB of empty subnegotiations | 16 ms, 0 log lines | 215 ms, 25,600 log lines |
| A 1 MB subnegotiation left open | about 1 MB kept | 43 MB kept |

- The subnegotiation cap is 1 MiB, against our 64 bytes. It is a private
  constant in the library. About 18 such clients would pass the live server's
  768 MiB memory limit.
- The existing flood test (1 MB of requests read within 2 seconds) fails.
- Bad input raises `ValueError` in several places, so each byte needs a guard.

The memory cap and the log flood can be worked around, by changing the private
constant and turning down the library's logger. The speed cannot.

## Recommendation

Keep our parser. It is smaller to reason about, about six times faster, and
already hardened and tested. Telnet option rules do not change, so it needs
little upkeep.

Look again if KBK needs GMCP, MSDP or MCCP (the data and compression
extensions many game clients use). telnetlib3 supports all three, and writing
them ourselves would change the balance.

The owner agreed on 2026-12-12. The unused methods this trial kept on hold are
gone: `request_do_sga`, `request_will_echo`, `request_wont_echo`, `_echo_byte`,
`send_ga`, and the two `telnet_echo` fields.
