# Sweep toolchain

Scripts the nightly uses on the build box. They are kept here because the box's
home directory does not survive a rebuild: after a reset, copy these back into
`~/nightly-apl/` instead of rewriting them.

    night_sweep.py <rows file> <start> <count>   run a slice of examples
    rerun_fails.py <rows file> <rerun file>      rerun failed rows at a bigger budget
    fetch_rows.py                                pull a night's rows back from its branch
    upload_rows.py <night YYYY-MM-DD>            push a night's files and verify by read-back

Always run the interpreter with the harness PYTHONPATH cleared, or pip and the
runner break on /root:

    env -u PYTHONPATH HOME=/home/sandbox PYTHONNOUSERSITE=1 ./env/python/bin/python3 ...

Budgets: warm up at ALARM_SECONDS=90 before any timed row, sweep at 10, rerun at
120. A cold box turns the first imports into 40-60 second stalls that a 10s
budget records as timeouts that are really cache misses.

    record_not_opened.py <night> <reason> [detail ...]   record a night that never opened

## A night that does not open

`record_not_opened.py` writes `reports/night-<night>.json` with `opened: false`,
`reason` and `detail`, and keeps any numbers a night that did open already
wrote. `upload_rows.py` already uploads that file, so the record reaches the
night's branch by the normal path. The night also gets one GitHub issue, which
is the only record that works when the box is the thing that failed; close that
issue in the same commit that records the night, naming where it landed.

## What stops a sweep, measured 2026-12-26

- `APL_NO_CACHE=1` is no longer forced on: the library index is part of the
  product now, and forcing it off makes startup read every package config twice.
- The per-row budget is `signal.setitimer`/SIGALRM, and SIGALRM does **not**
  interrupt the library scan: the scan runs inside the import/transpile path and
  the handler never lands (measured: an import alone is 0.03s, but a sweep of one
  row sat past 80s with `ALARM_SECONDS=10` and wrote nothing). So one hung
  library still stops the whole slice, and the row timeout does not fire.
- The fix has to be a process boundary, not a signal: run each row (or each
  slice) in a child with `subprocess.run(..., timeout=...)`, which the OS
  enforces, and let the parent write the "hung at startup" row. That is the next
  change to night_sweep.py; it is not in yet because it could not be verified on
  a rebuilt box in the time available.
- Resume is also still missing: the rows file is appended per row, so it is
  already the checkpoint, but a re-run of the same slice re-runs rows already in
  it. Skipping files already present is a small patch that is written and not
  committed, for the same reason.

## The startup cost, measured 2026-12-26

`core/runner/inline_replacer.py` builds its library map at import from
`ENTRIES`, calling `loaded(entry)` for every installed library. On this store
(7,017 packages) that loop took **about 70 seconds**: a probe that printed each
entry name and loaded it reached 5,201 entries in 70s, and every one of those
libraries loads in ~0.02s on its own. So the stall is not one bad library, it is
7,017 of them in a row, in every process that transpiles anything.

That is why every row of the sweep timed out today at 10s and again at 90s: the
first transpile in a fresh process pays the whole 70 seconds before the example
runs.

Design that follows from it:

- one process per slice (`night_sweep_worker.py`), because a process per row
  would pay 70s per row;
- the slice child is started in its own session and killed with its process
  group at a wall-clock budget (`STARTUP_BUDGET` + count x (ALARM + GRACE)),
  because SIGALRM cannot preempt the hang;
- rows are appended as they finish and skipped on re-run, so a killed slice
  costs the row it died on.

Open, and the next thing to measure: why the same import cost a few seconds on
2026-12-23 (108 rows in 71.8s in one process) and ~70s today. Candidates are the
store growing to 7,017 and the box being slower after the rebuild. Until that is
answered, a slice inside one bash call (about 110s) fits roughly 40 rows.
