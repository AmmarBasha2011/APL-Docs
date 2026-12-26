"""Record a night that never opened, without needing the sweep to have run.

    record_not_opened.py <night YYYY-MM-DD> <reason> [detail ...]

A night that does not open must leave a record. The sweep cannot write it,
because the sweep is what did not run, so this writes reports/night-<night>.json
directly:

    {"night": "...", "opened": false, "reason": "sandbox",
     "detail": "...", "recorded_at": "..."}

If a night-<night>.json already exists (a night that opened earlier and then
lost its sweep), its other fields are kept and only opened/reason/detail are
set, so this never wipes numbers that were measured.

The file is picked up by upload_rows.py, which already uploads
night-<night>.json to the night's branch, so the record reaches the branch by
the normal path. When the night is later recorded for real, close the GitHub
issue that recorded it (one issue per night that did not open) in the same
commit or straight after it, naming where it was recorded.
"""
import json
import sys
import time
from pathlib import Path

if len(sys.argv) < 3:
    raise SystemExit('usage: record_not_opened.py <night YYYY-MM-DD> <reason> [detail ...]')
night, reason = sys.argv[1], sys.argv[2]
detail = ' '.join(sys.argv[3:])

reports = Path.home() / 'nightly-apl' / 'reports'
reports.mkdir(parents=True, exist_ok=True)
path = reports / ('night-%s.json' % night)
record = {}
if path.exists():
    try:
        record = json.loads(path.read_text(encoding='utf-8'))
    except ValueError:
        record = {}
record.update({'night': night, 'opened': False, 'reason': reason,
               'detail': detail, 'recorded_at': time.strftime('%Y-%m-%dT%H:%M:%S')})
tmp = path.with_suffix('.json.tmp')
tmp.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
tmp.replace(path)
print(json.dumps({'night': night, 'opened': False, 'reason': reason,
                  'path': str(path), 'detail': detail}, ensure_ascii=False), flush=True)
