"""Load every library in its own process, with a hard timeout the OS enforces.

    lib_timeout.py [--night YYYY-MM-DD] [--alarm 10] [--start N] [--count M]
    lib_timeout.py --only <folder-name>

One library that hangs at startup used to stop a whole night. The sweep's
per-row budget is SIGALRM, and SIGALRM does not interrupt the library scan:
measured 2026-12-26 on the box, importing core.runner.execution takes 0.03s but
a one-row sweep sat past 80 seconds with ALARM_SECONDS=10 and wrote nothing. A
signal cannot preempt that work; a process boundary can.

So each library is loaded in a child process, started in its own session, and
the parent kills the whole group when the budget runs out. Nothing of the hung
library survives: the child is the only thing that touched it, and it is dead
before the next library starts.

Everything a library needs, including reading its own apl-library.json, happens
in the child. The parent only walks the store with os.scandir, which is cheap
and cannot block on one package's config.

Writes reports/libcheck-<night>.json every CHECKPOINT_EVERY libraries (atomic
replace) so a killed session resumes: folders already in the checkpoint are
skipped. The last line is JSON and carries the numbers: loaded, timed out,
failed, not attempted, last folder.
"""
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

base = Path.home() / 'nightly-apl'
ENV = base / 'nightly-2026-12-10/env'
STORE = ENV / 'libraries'
reports = base / 'reports'
reports.mkdir(parents=True, exist_ok=True)

args = sys.argv[1:]
night = time.strftime('%Y-%m-%d')
alarm = float(os.environ.get('ALARM_SECONDS', '10'))
start = 0
count = None
only = None
i = 0
while i < len(args):
    if args[i] == '--night':
        night = args[i + 1]; i += 2
    elif args[i] == '--alarm':
        alarm = float(args[i + 1]); i += 2
    elif args[i] == '--start':
        start = int(args[i + 1]); i += 2
    elif args[i] == '--count':
        count = int(args[i + 1]); i += 2
    elif args[i] == '--only':
        only = args[i + 1]; i += 2
    else:
        raise SystemExit('unknown argument: %s' % args[i])

CHECKPOINT_EVERY = int(os.environ.get('CHECKPOINT_EVERY', '25'))
hung_path = reports / ('hung-%s.jsonl' % night)
ckpt_path = reports / ('libcheck-%s.json' % night)

CHILD = r'''
import importlib.util, json, sys
from pathlib import Path
folder = Path(sys.argv[1])
sys.path.insert(0, sys.argv[2])
meta = json.loads((folder / 'apl-library.json').read_text(encoding='utf-8'))
name = meta.get('name') or folder.name
entry = meta.get('entry') or ''
module = Path(entry).stem if entry.endswith('.py') else name + '_funcs'
path = folder / (entry or (module + '.py'))
spec = importlib.util.spec_from_file_location('apl_library.' + module, path)
if spec is None or spec.loader is None:
    raise SystemExit('no loader for %s' % path)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)
print('loaded', module)
'''


def load_one(folder, python):
    """(status, seconds, detail) for one library, in a child we can kill."""
    env = dict(os.environ)
    env.pop('PYTHONPATH', None)
    env.update(APL_HOME=str(ENV), APL_LIBRARIES=str(STORE))
    started = time.time()
    proc = subprocess.Popen([python, '-c', CHILD, str(folder), str(base / 'APL')],
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, env=env, start_new_session=True)
    try:
        out, err = proc.communicate(timeout=alarm)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.communicate()
        return 'timed out', round(time.time() - started, 2), 'killed after %gs' % alarm
    seconds = round(time.time() - started, 2)
    if proc.returncode == 0:
        return 'loaded', seconds, ''
    return 'failed', seconds, err.decode('utf-8', 'replace').strip().splitlines()[-1][:200] if err else ''


def write_checkpoint(state):
    tmp = ckpt_path.with_suffix('.json.tmp')
    tmp.write_text(json.dumps(state, ensure_ascii=False), encoding='utf-8')
    os.replace(tmp, ckpt_path)


if only:
    status, seconds, detail = load_one(STORE / only, sys.executable)
    rec = {'library': only, 'status': status, 'seconds': seconds, 'detail': detail}
    print(json.dumps(rec, ensure_ascii=False))
    with hung_path.open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    raise SystemExit(0 if status == 'loaded' else 1)

folders = []
with os.scandir(STORE) as it:
    for entry in it:
        try:
            if entry.is_dir(follow_symlinks=False):
                folders.append(entry.name)
        except OSError:
            continue
folders.sort()

state = {'night': night, 'done': {}, 'alarm_s': alarm, 'store': str(STORE)}
if ckpt_path.exists():
    try:
        state = json.loads(ckpt_path.read_text(encoding='utf-8'))
    except ValueError:
        pass
done = state.setdefault('done', {})

todo = [f for f in folders[start:start + count if count is not None else None] if f not in done]
loaded = timed_out = failed = 0
last = ''
for position, folder in enumerate(todo, 1):
    status, seconds, detail = load_one(STORE / folder, sys.executable)
    done[folder] = {'status': status, 'seconds': seconds}
    last = folder
    if status == 'loaded':
        loaded += 1
    elif status == 'timed out':
        timed_out += 1
        rec = {'library': folder, 'status': status, 'seconds': seconds, 'detail': detail}
        with hung_path.open('a', encoding='utf-8') as f:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
        print('timed out: %s after %ss' % (folder, seconds), flush=True)
    else:
        failed += 1
    if position % CHECKPOINT_EVERY == 0:
        state.update({'loaded': loaded, 'timed_out': timed_out, 'failed': failed,
                      'last': last, 'updated': time.strftime('%Y-%m-%dT%H:%M:%S')})
        write_checkpoint(state)

state.update({'loaded': loaded, 'timed_out': timed_out, 'failed': failed, 'last': last,
              'updated': time.strftime('%Y-%m-%dT%H:%M:%S')})
write_checkpoint(state)
summary = {'night': night, 'libraries': len(folders), 'attempted': len(todo),
           'loaded': loaded, 'timed_out': timed_out, 'failed': failed,
           'already_done': len(folders) - len(todo), 'last': last,
           'not_attempted': len(folders) - len(todo) - len(todo)}
print(json.dumps(summary, ensure_ascii=False), flush=True)
print('loaded %d, timed out %d, failed %d of %d attempted; %d already done; last %s'
      % (loaded, timed_out, failed, len(todo), len(folders) - len(todo), last or '-'), flush=True)
