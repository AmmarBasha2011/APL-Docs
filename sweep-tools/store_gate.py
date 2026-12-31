"""The night's open: repair a store that came back smaller than the ledger.

A box restart can roll the library store back under the ledger, so the night
starts by comparing what is on disk with what the ledger last recorded. If the
store is smaller, the verified libraries the ledger knows about are re-installed
inside a fixed slice of time (REPAIR_CAP, 20 minutes by default). Whatever does
not fit is named, never hidden.

Either way the night's record gets the three numbers - store count, ledger
count, delta - so a mismatch is visible without anyone having to look for it.
"""
import json, os, subprocess, sys, time
from pathlib import Path

BASE = Path.home() / 'nightly-apl'
STORE = BASE / 'nightly-2026-12-10/env/libraries'
LEDGER_STORE = BASE / 'ledger-wt/sweep-tools/ledger/store.json'
TOOL = BASE / 'install_parallel.py'
PY = str(BASE / 'env/python/bin/python3')


def folders():
    return len([p for p in STORE.iterdir() if p.is_dir()])


def ledger_folders():
    try:
        return json.loads(LEDGER_STORE.read_text(encoding='utf-8')).get('folders')
    except Exception:
        return None


def main(argv):
    night = argv[1] if len(argv) > 1 else time.strftime('%Y-%m-%d')
    cap = int(os.environ.get('REPAIR_CAP', '1200'))
    before, ledger = folders(), ledger_folders()
    delta = (before - ledger) if ledger is not None else None
    print('STORE-GATE open: store=%d ledger=%s delta=%s' % (before, ledger, delta), flush=True)
    repaired = failed = not_attempted = 0
    seconds = 0.0
    if ledger is not None and before < ledger:
        t = time.time()
        env = dict(os.environ, STORE=str(STORE), WORKERS=os.environ.get('WORKERS', '6'),
                   PER=os.environ.get('PER', '300'), STORE_REPAIR_SECONDS=str(cap))
        p = subprocess.run([PY, '-u', str(TOOL)], capture_output=True, text=True, env=env)
        seconds = round(time.time() - t, 1)
        for line in (p.stdout or '').splitlines():
            if line.startswith(('REPAIR:', 'REPAIR-DONE:', 'REPAIR-FAIL')):
                print(line, flush=True)
            if line.startswith('REPAIR-DONE:'):
                parts = dict(kv.split('=', 1) for kv in line.split()[1:] if '=' in kv)
                repaired = int(parts.get('repaired', 0))
                failed = int(parts.get('failed', 0))
                not_attempted = int(parts.get('not-attempted', 0))
    after = folders()
    block = {'store_folders': after, 'ledger_folders': ledger,
             'delta': (after - ledger) if ledger is not None else None,
             'repaired': repaired, 'repair_failed': failed,
             'repair_not_attempted': not_attempted, 'repair_seconds': seconds}
    rec_path = BASE / 'reports' / ('night-%s.json' % night)
    rec = {}
    if rec_path.exists():
        try:
            rec = json.loads(rec_path.read_text(encoding='utf-8'))
        except Exception:
            rec = {}
    rec.setdefault('night', night)
    rec['store'] = block
    rec_path.parent.mkdir(parents=True, exist_ok=True)
    rec_path.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding='utf-8')
    print('STORE-GATE %s' % json.dumps(block, ensure_ascii=False), flush=True)
    if block['delta'] is not None and block['delta'] < 0:
        print('STORE-DEFICIT: store=%d ledger=%d delta=%+d repaired=%d failed=%d not_attempted=%d - the night sweeps what is there and the report says this number'
              % (after, ledger, block['delta'], repaired, failed, not_attempted), flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
