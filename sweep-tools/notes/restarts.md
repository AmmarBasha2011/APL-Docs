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

## Correction, 11:49: the uptime gate was the problem, not the box

Every wake from 10:19 to 11:49 read `uptime` as 0 minutes and held without
running a window. That gate was wrong. Inside those same turns, commands ran
fine: a git fetch, commit and push completed at 10:25 in 17 seconds, and three
windows ran to their own timeouts at 11:46 (40s), 11:47 (23s) and 11:48 (85s),
each ending with a pushed ledger commit.

So `uptime` reading 0 at the start of a turn does not mean a window will be cut.
It has been true at every wake for the last three hours, and every one of those
wakes threw away a window that would have finished.

What the windows showed once they were allowed to run:

- 11:46 setup push: ledger 8f563bb -> 99e22cb, store 7,077 folders.
- 11:47 short window (PER=20): 2 attempted, 0 landed, both exit=-1 at 20s, push a16d455.
- 11:48 long window (PER=80, 3 workers): 3 attempted, 0 landed, all exit=-1 at
  80s, store 7,077 -> 7,080, push 1f51259.

exit=-1 is a timeout, not a failure: those names are retried at a longer limit
and are not measured until they finish.

New shape, written into the wake: no uptime gate, two or three 95-second windows
per wake, one bash call each.

Also visible at every window: the store held 7,077 folders against a ledger high
water of 7,104, so 140 libraries the ledger records as verified are no longer on
disk. They are in the pending queue as repair or missing.

## 11:53: the windows landed nothing because stdin was not /dev/null

After the uptime gate came off, four windows still showed `attempted=N landed=0`
with every name at exactly the per-name limit. That was not slowness. The APL
installer asks a question on stdin for a library whose dependencies it has to
settle, and `subprocess.run` in the worker inherits the window's stdin, so the
installer sat waiting for an answer until the limit killed it.

The same command, same box, same store, run by hand: localpy 1.3s, llm2geneset
1.3s, all three of a batch concurrently in 3.4s. `pip install --target` into the
17,916-entry site-packages: 0.34s. Nothing was ever slow.

With `< /dev/null` on the window command, the next window at 11:51 landed
2 of 3: nanows verified in 42.5s, mgraph_ai_serverless verified in 56.6s,
nlpguard timed out at 80s and is not measured. Store 7,083 to 7,086, ledger
push c9dfd80.

The rule was already in place for the test suite and I had dropped it for the
gap windows. It is now written into the wake prompt itself, so the window
command carries it every time.

Landing rate to expect from a window of this shape: about two libraries per
84 seconds. Against 1,372 missing and 458 to repair, that is roughly 21 hours
of window time, which is why the long uninterrupted rebuild still matters.

## 12:08: the store rolls back at every restart, so a window cannot bank a library

The windows now land. They just do not keep what they land.

Between 11:53 and 11:56 I installed and verified nine libraries: peasant,
promptrefiner, obs_ws_client, onecompiler, pytest_sqlalchemy, rivusio,
sh_downloader, simpleraghuggingface and nanows, plus two more in the window that
followed. At 12:08, after the restart that opened this turn, every one of those
folders was gone from the store. The only folder from that set still on disk is
yarl, installed inside this turn.

The folder count tells the same story: it climbed 7,075 -> 7,080 -> 7,083 ->
7,086 -> 7,089 -> 7,092 -> 7,095 -> 7,098 across the turn, then the next turn
opened at 7,075 again. Verified went 6,665 -> 6,676 and came back to 6,665.

So the honest sentence is: the box restores the store from an older save at each
restart, and the store has been pinned at 7,075 folders and 6,665 verified since
this morning no matter how many windows run.

What that does and does not mean:

- The ledger still records what installed, how long it took, and what the gate
  said. That part is pushed and survives, so the queue advances and the timing
  map accumulates.
- The libraries themselves do not survive. Nothing closes the gap while this
  holds.
- The 152 verified names with no folder on disk are this mechanism, not a bug in
  the install path.

Until the box stops restoring an old save, a window buys measurement, not
repair. That is worth saying plainly rather than reporting a count that will be
gone by the next turn.

## 2027-01-02: the sweep block was substitute_all, and it is fixed

The first transpile in a process loaded every installed library, and
substitute_all runs once per line, so the whole store was loaded again for every
line of every program. faulthandler on the stuck first row showed it directly:
substitute_all -> loaded -> module -> read_config, 7,078 times.

Fix on branch fix/library-word-index, PR #982: a word index built once per
process maps each library to the words its tables declare, and a line only loads
a library whose words appear in it as a substring. Libraries with unknown words,
or that ship a substitute function instead of tables, are always processed, so
the fallback is full work and never a partial pass. A substitute returning None
now leaves the text unchanged.

Measured on the 7,078-library store:
- before: first example row did not finish in 105 seconds.
- after: whole process 7.2s, and a 12-row slice 12 of 12 ok in 26.6s
  (first row 4.6s including the index build, then 1.0-2.6s a row).
- suite after: 203 of 205 scripts pass in the loop, test_gui passes solo at 34s,
  test_bench does not finish in 100s (it also did not before the change).
- bandit after: 13, the baseline.

Two things the next run needs to know:
1. night_sweep.py dies on a missing directory: reports/checkpoint-reports must
   exist before it runs, or the parent raises FileNotFoundError and reports
   swept 0 without starting a row.
2. The worker runs fine directly and writes each row as it goes:
   night_sweep_worker.py <rows file> <start> <count> with ALARM_SECONDS=10.
