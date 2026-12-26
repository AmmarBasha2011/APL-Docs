"""Run a slice of examples under a wall-clock budget, and report what happened.

    night_sweep.py <rows file> <start> <count> [night YYYY-MM-DD]

The slice runs in one child process (night_sweep_worker.py) because the first
transpile in a process loads every installed library: about 70 seconds on a
store of 7,017 libraries, measured 2026-12-26, and fast for every row after it.
A process per row would pay that 70 seconds per row.

The child is started in its own session and killed with its whole process group
when the budget runs out. That is the fix for the failure that cost nights: the
per-row budget inside the child is SIGALRM, and SIGALRM does not interrupt a
hang inside C code (measured: one row sat past 80 seconds at ALARM_SECONDS=10
and wrote nothing). A process boundary is enforced by the OS, so the parent
always gets control back, writes what it knows, and exits.

Budget: STARTUP_BUDGET (default 180s) plus count x (ALARM_SECONDS + GRACE).
A slice that dies leaves the rows it finished on disk; the next call re-runs the
same slice and the worker skips the rows already there, so a hang costs the row
it hung on and nothing else.

Report: the last two lines are JSON and a sentence with swept, ok, failed,
skipped, not done, the last row and whether the child was killed.
"""
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

T0 = time.time()
base = Path.home() / 'nightly-apl'
reports = base / 'reports'
reports.mkdir(parents=True, exist_ok=True)

ALARM = float(os.environ.get('ALARM_SECONDS', '10'))
GRACE = float(os.environ.get('KILL_GRACE', '10'))
STARTUP_BUDGET = float(os.environ.get('STARTUP_BUDGET', '180'))
CHECKPOINT_EVERY = int(os.environ.get('CHECKPOINT_EVERY', '25'))

if len(sys.argv) < 4:
    raise SystemExit('usage: night_sweep.py <rows file> <start> <count> [night]')
rows_file, start, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
night = sys.argv[4] if len(sys.argv) > 4 else rows_file.rsplit('.', 1)[0].replace('sweep-', '')

rows_path = reports / rows_file
ckpt_path = reports / ('checkpoint-%s.json' % rows_file)
hung_path = reports / ('hung-%s.jsonl' % night)

budget = STARTUP_BUDGET + count * (ALARM + GRACE)
worker = Path(__file__).with_name('night_sweep_worker.py')
env = dict(os.environ)
env.pop('PYTHONPATH', None)
env.update(APL_SWEEP_BASE=str(base))

started = time.time()
proc = subprocess.Popen([sys.executable, '-u', str(worker), rows_file, str(start), str(count)],
                        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE, env=env, start_new_session=True)
killed = False
out = b''
try:
    out, err = proc.communicate(timeout=budget)
except subprocess.TimeoutExpired:
    killed = True
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    out, err = proc.communicate()

rows = []
if rows_path.exists():
    for line in rows_path.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except ValueError:
            continue

slice_rows = [r for r in rows if r.get('file')]
done_names = {r['file'] for r in slice_rows}
paths = sorted((base / 'APL-Examples/examples').glob('*.apl'),
               key=lambda p: int(p.name.split('.')[0].split('-')[0]))
mine = [p.name for p in paths[start:start + count]]
in_slice = [r for r in slice_rows if r['file'] in set(mine)]
ok = sum(1 for r in in_slice if r.get('ok'))
failed = len(in_slice) - ok
last_row = in_slice[-1]['file'] if in_slice else ''

if killed:
    rec = {'slice_hung': True, 'rows_file': rows_file, 'start': start, 'count': count,
           'budget_s': round(budget, 1), 'last_row': last_row,
           'at': time.strftime('%Y-%m-%dT%H:%M:%S')}
    with hung_path.open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')

state = {'rows_file': rows_file, 'night': night, 'start': start, 'count': count,
         'swept': len(in_slice), 'ok': ok, 'failed': failed,
         'not_done': max(0, count - len(in_slice)), 'last_row': last_row,
         'killed_at_budget': killed, 'budget_s': round(budget, 1),
         'updated': time.strftime('%Y-%m-%dT%H:%M:%S')}
tmp = ckpt_path.with_suffix('.json.tmp')
tmp.write_text(json.dumps(state, ensure_ascii=False), encoding='utf-8')
os.replace(tmp, ckpt_path)

state['wall_s'] = round(time.time() - T0, 1)
print(json.dumps(state, ensure_ascii=False), flush=True)
print('swept %d of %d: ok %d, failed %d, not done %d; last row %s; %s'
      % (len(in_slice), count, ok, failed, state['not_done'], last_row or '-',
         'killed at the %ds budget' % budget if killed else 'child exited normally'),
      flush=True)
raise SystemExit(3 if killed else 0)
