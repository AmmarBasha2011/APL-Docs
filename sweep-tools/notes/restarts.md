# Restarts and what was running

A table beats a feeling. Times are EET.

| when | work in flight just before | store before -> after | memory peak seen |
| --- | --- | --- | --- |
| 04:58 | 6-worker install window, several torch-sized deps | 7,066 -> 7,017 | not sampled |
| 05:15 | 6-worker install window | ~7,028 -> 7,017 | not sampled |
| 06:56 | solo repair slot (ema_pytorch, 97s) | 7,127 -> 7,017 | not sampled |
| 07:13 | 6-worker gap window | home directory briefly unavailable, recovered | not sampled |
| 07:18 | gap window plus solo repair (zfit) | 7,104 -> 7,030 | not sampled |
| 07:41 | gap window (keepercommander, lightly) | 7,090 -> 7,030 | not sampled |

## Memory, measured during real work

- 6-worker install window: peak 912 MB used.
- Solo heavy repair (the pattern before two of the restarts): peak 343 MB.
- No out-of-memory kill recorded.

Memory did not approach the limit in either case, so memory pressure is not the
explanation for these restarts.

## What this means for the work

Anything that only lives on this disk can be lost between runs; the library
store is the main casualty. What is pushed survives: APL main, the sweep-tools
branch, and the install-ledger branch with its records and verdicts. So the
ledger, not the store, is the record of what has been installed and verified,
and the store is rebuilt from it after a loss.

## Idle test

08:22 — boot one minute old, store 7,074, no window run this wake on purpose.
The question: does the box restart while nothing heavy is running? If it does,
the installs are not the cause and the restarts are environmental. If it stays
up through an idle wake and goes down right after a heavy one, the load is
implicated after all.

## Idle test result

08:26 — the box booted again (uptime 0 minutes) after an idle period with no
installs running: the previous wake did nothing but read state at 08:22.

So the restarts happen with no load from this work. They are environmental, not
caused by the installs, and no window shape avoids them. What that leaves is the
discipline already in place: short windows that finish and push inside the gap
between restarts, and the ledger as the record that survives.

## 08:30 – 10:25: two hours, no window finished

Every wake in this stretch read `uptime` and found 0–2 minutes: the box was
back from a restart each time. No install window was started, because a window
cut mid-run lands nothing and the push is what counts.

The ledger is where it was at the last successful push: catalogue 8,556,
present 7,045, verified 6,665, needs repair 464, never installed 1,511,
folders 7,075 (high water 7,104). Nothing has regressed; nothing has advanced.

10:41 — booted again (uptime 0 min). Still restarting every few minutes; no window started.

11:04 — booted again (uptime 0 min). No window started.
