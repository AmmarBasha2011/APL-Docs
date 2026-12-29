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

## A cold box records timeouts that are not timeouts (measured 2026-12-28)

After a rebuild or a long pause, the first run that uses the transpile index pays
to build it: over 60 seconds, long enough to be killed by a 120-second call and
long enough to be recorded as a row timeout. The second run takes about 5
seconds. Warm the box with one throwaway run before any timed measurement, and
never read a first-run timeout on a freshly started box as a slow program.

Measured at 154f053 with 7,017 installed libraries: first run of
`tests/cases/01_basics.apl` killed at 60s, the next run 5.06s with the index,
10.8s with APL_NO_CACHE=1.

## The catalog is ahead of the store (2026-12-28)

The repository catalog holds 8,456 libraries (after #917, wave 3) while the
installed store `nightly-2026-12-10/env/libraries` holds 7,017. Every number a
sweep reports is measured against the 7,017 that are installed, so 1,439
catalog entries are neither installed nor exercised. A sweep that says "2,008 of
2,008" says nothing about those 1,439. Install them (the delta-install stage)
before claiming the catalog is verified.

## Bandit's baseline moves when a PR adds a finding (2026-12-28)

Night 2026-12-27 measured 14 findings at 154f053 against the 13 baseline set at
7429454. The extra one is `core/runner/inline_replacer.py:129`, the deliberate
`except Exception: continue` in `_warn_about_broken_libraries` that #882 added:
its job is to keep one broken library from stopping the whole run. It needs a
`nosec` with that reason written next to it, not a re-baseline.

The gate lesson is separate and bigger: a PR can land a new bandit finding
because nothing compares the PR's count against the baseline at merge time. The
count is only checked by a nightly that runs hours later, and a night that goes
from 13 to 14 is then a failed night for a reason nobody chose.

### The cold penalty is bigger than one run (measured 2026-12-29)

On a freshly started box the substitution pass of a library-using case took over
100 seconds per run, and it stayed that way for the first several passes. Only
after roughly eight minutes of full passes did the same case at the same commit
drop to 4.0 seconds. Warming with one throwaway run is not enough.

The proof that this is the box and not the code: with the box warm, a clean
worktree at 154f053 measured 6.8s, at be19583 4.3s, at its parent 4.2s, at
8f9f032 4.2s and at 8060846 4.0s, while the same 8060846 case had taken over
100s minutes earlier. Bisect performance only after the box is warm, or every
commit looks like a regression.
