"""Rerun every row that failed at its budget, at a larger one.

Usage: ALARM_SECONDS=120 python3 rerun_fails.py <rows file> <rerun file>
Resumable: files already in the rerun file are skipped.
"""
import contextlib, io, json, os, signal, sys, time
from pathlib import Path

base = Path.home() / 'nightly-apl'
ENV = base / 'nightly-2026-12-10/env'
os.environ.update(APL_HOME=str(ENV), APL_LIBRARIES=str(ENV / 'libraries'), APL_NO_CACHE='1')
sys.path.insert(0, str(base / 'APL'))
from core.runner.execution import Compilation, execute

ALARM = float(os.environ.get('ALARM_SECONDS', '120'))
src_file, out_file = sys.argv[1], sys.argv[2]
rows = [json.loads(l) for l in (base / 'reports' / src_file).read_text(encoding='utf-8').splitlines() if l.strip()]
seen, fails = set(), []
for r in rows:
    if not r['ok'] and r['file'] not in seen:
        seen.add(r['file'])
        fails.append(r['file'])
out = base / 'reports' / out_file
done = [json.loads(l)['file'] for l in out.read_text(encoding='utf-8').splitlines() if l.strip()] if out.exists() else []

class Timeout(Exception):
    pass

def alarm(*a):
    raise Timeout(f'timeout {ALARM:g} second')

signal.signal(signal.SIGALRM, alarm)
sys.stdin = open('/dev/null')

ex = base / 'APL-Examples/examples'
rescued = still = 0
for name in fails:
    if name in done:
        continue
    p = ex / name
    source = p.read_text(encoding='utf-8')
    buf = io.StringIO()
    rec = {'file': name, 'ok': False}
    t0 = time.time()
    signal.setitimer(signal.ITIMER_REAL, ALARM)
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            execute(Compilation(source, str(p)), {'__name__': '__main__'})
        rec['ok'] = True
        rescued += 1
    except BaseException as e:
        rec['error'] = type(e).__name__ + ': ' + str(e)[:300]
        still += 1
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    rec['seconds'] = round(time.time() - t0, 3)
    rec['output'] = buf.getvalue()[-800:]
    with out.open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
print(json.dumps({'to_rerun': len(fails), 'rescued': rescued, 'still_failing': still,
                  'remaining': len(fails) - rescued - still}), flush=True)
