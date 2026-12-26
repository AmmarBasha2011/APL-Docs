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
