"""Run one slice of examples in this process.

Started by night_sweep.py, not by hand:

    night_sweep_worker.py <rows file> <start> <count>

Why one process per slice and not one per row: the first transpile in a process
builds the library map in core/runner/inline_replacer.py from ENTRIES, which
loads every installed library. On a store of 7,017 libraries that measured
about 70 seconds on 2026-12-26, and every later row in the same process is fast
(the 2026-12-23 sweep ran 108 rows in 71.8 seconds in total). A process per row
would pay that 70 seconds 2,008 times.

Each row is bounded by SIGALRM. That budget does not preempt a hang inside C
code (measured 2026-12-26), which is why the parent also enforces a wall-clock
budget on this whole process and kills it: a row that hangs costs that row, and
the next call resumes from the rows file.
"""
import contextlib
import io
import json
import os
import signal
import sys
import time
from pathlib import Path

base = Path.home() / 'nightly-apl'
ENV = base / 'nightly-2026-12-10/env'
os.environ.update(APL_HOME=str(ENV), APL_LIBRARIES=str(ENV / 'libraries'))
sys.path.insert(0, str(base / 'APL'))

ALARM = float(os.environ.get('ALARM_SECONDS', '10'))
rows_file, start, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rows_path = base / 'reports' / rows_file


class Timeout(Exception):
    pass


def _alarm(*_a):
    raise Timeout('timeout %gs' % ALARM)


signal.signal(signal.SIGALRM, _alarm)
sys.stdin = open('/dev/null')

from core.runner.execution import Compilation, execute

already = set()
if rows_path.exists():
    for line in rows_path.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        if rec.get('file'):
            already.add(rec['file'])

paths = sorted((base / 'APL-Examples/examples').glob('*.apl'),
               key=lambda p: int(p.name.split('-')[0]))
mine = paths[start:start + count]

swept = ok = failed = skipped = 0
last = ''
for p in mine:
    if p.name in already:
        skipped += 1
        continue
    source = p.read_text(encoding='utf-8')
    buf = io.StringIO()
    rec = {'file': p.name, 'ok': False}
    t0 = time.time()
    signal.setitimer(signal.ITIMER_REAL, ALARM)
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            execute(Compilation(source, str(p)), {'__name__': '__main__'})
        rec['ok'] = True
        ok += 1
    except Timeout as e:
        rec['error'] = 'Timeout: ' + str(e)
    except BaseException as e:
        rec['error'] = type(e).__name__ + ': ' + str(e)[:300]
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    if not rec['ok']:
        failed += 1
    rec['seconds'] = round(time.time() - t0, 3)
    rec['output'] = buf.getvalue()[-800:]
    with rows_path.open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    swept += 1
    last = p.name
    print('ROW ' + json.dumps({'file': p.name, 'ok': rec['ok'],
                               'seconds': rec['seconds']}, ensure_ascii=False), flush=True)

print(json.dumps({'worker': True, 'rows_file': rows_file, 'swept': swept, 'ok': ok,
                  'failed': failed, 'skipped_existing': skipped,
                  'last_row': last}, ensure_ascii=False), flush=True)
