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

Redirect stdin on every suite run. `tests/run_tests.py` reads stdin in a few
cases; without a redirect those cases block forever and the suite produces no
result at all, which looks like a hang rather than a failure. Always:

    env -u PYTHONPATH HOME=/home/sandbox PYTHONNOUSERSITE=1 ./env/python/bin/python3 tests/run_tests.py < /dev/null

"No output from the suite" is a defect in how it was launched, never a slow
test. A full run takes about 72 seconds once stdin is closed.

## Bandit ratchet

One canonical measurement, so the number can fail a ratchet. This is the
invocation the repo's bandit workflow uses, so it is the one that counts:

    env -u PYTHONPATH HOME=/home/sandbox PYTHONNOUSERSITE=1 ../env/python/bin/python3 \
      -m bandit -r . -c .bandit.yaml -x ./tests,./.git,./editors/vscode,./node_modules \
      -f json -o reports/bandit-<night>.json

Do not add -ll or -lll: it drops every low-severity finding (B112, B108) and
silently changes the number without changing the code.

Baseline: **13 findings at 7429454** (measured 2026-12-25, bandit 1.9.4) -
B112 x8, B311 x2, B606, B605, B406. The same command at 3ad3efd the same night
also gives 13 with the same distribution.

Superseded: the numbers carried before 2026-12-25 (10 at 3f62ef4, 11 at
12a7caf, 12 at a5db6a7, 11 at 3ad3efd). The 11 recorded for 3ad3efd does not
reproduce with the canonical command - that commit measures 13 - so those
numbers came from a different invocation and cannot be compared with this one.
Carry one baseline, not two.

Ratchet: above 13 fails the night. Do not widen .bandit.yaml skips; fix code.
