"""Upload one night's files to its throwaway branch and verify by read-back.

Usage: python3 upload_rows.py <night YYYY-MM-DD> [file ...]
Defaults to rows.jsonl, warmup.jsonl, rerun.jsonl, gaps.jsonl, census.jsonl and night.json
for that night, skipping any that do not exist locally.
"""
import base64, json, sys, urllib.error, urllib.request
from pathlib import Path

REPO = 'AmmarBasha2011/APL-Docs'
NIGHT = sys.argv[1] if len(sys.argv) > 1 else None
if not NIGHT:
    raise SystemExit('usage: upload_rows.py <night YYYY-MM-DD> [file ...]')
BRANCH = f'sweep-{NIGHT}'
TOKEN_PATH = Path('/home/sandbox/.vault/github-token-ammarbasha2011-3a3e9d/password')
token = TOKEN_PATH.read_text().strip()

def api(method, url, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
        'Content-Type': 'application/json', 'User-Agent': 'apl-sweep'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode() or '{}')
    except urllib.error.HTTPError as e:
        return {'error': e.code, 'body': e.read().decode()[:200]}

refs = f'https://api.github.com/repos/{REPO}/git/ref/heads/{BRANCH}'
if api('GET', refs).get('error') == 404:
    base = api('GET', f'https://api.github.com/repos/{REPO}/git/ref/heads/status').get('object', {}).get('sha')
    made = api('POST', f'https://api.github.com/repos/{REPO}/git/refs', {'ref': f'refs/heads/{BRANCH}', 'sha': base})
    print(json.dumps({'branch_created': BRANCH, 'ref': made.get('ref'), 'error': made.get('error')}), flush=True)

reports = Path.home() / 'nightly-apl' / 'reports'
names = sys.argv[2:] or [f'sweep-{NIGHT}.jsonl', f'warmup-{NIGHT}.jsonl', f'rerun-{NIGHT}.jsonl',
                         f'gaps-{NIGHT}.jsonl', f'census-{NIGHT}.jsonl', f'night-{NIGHT}.json']
mapping = {f'sweep-{NIGHT}.jsonl': 'rows.jsonl', f'warmup-{NIGHT}.jsonl': 'warmup.jsonl',
           f'rerun-{NIGHT}.jsonl': 'rerun.jsonl', f'gaps-{NIGHT}.jsonl': 'gaps.jsonl',
           f'census-{NIGHT}.jsonl': 'census.jsonl', f'night-{NIGHT}.json': 'night.json'}
for local in names:
    p = reports / local
    if not p.exists():
        continue
    remote = f'sweep/{NIGHT}/{mapping.get(local, local)}'
    url = f'https://api.github.com/repos/{REPO}/contents/{remote}?ref={BRANCH}'
    cur = api('GET', url)
    body = {'message': f'{NIGHT} {mapping.get(local, local)}', 'branch': BRANCH,
            'content': base64.b64encode(p.read_bytes()).decode()}
    if cur.get('sha'):
        body['sha'] = cur['sha']
    put = api('PUT', f'https://api.github.com/repos/{REPO}/contents/{remote}', body)
    back = api('GET', url)
    verdict = 'no-read-back'
    if back.get('content'):
        text = base64.b64decode(back['content']).decode('utf-8')
        if p.suffix == '.jsonl':
            lr = len([l for l in p.read_text(encoding='utf-8').splitlines() if l.strip()])
            rr = len([l for l in text.splitlines() if l.strip()])
            verdict = 'ok' if lr == rr else f'mismatch {rr}!={lr}'
        else:
            verdict = 'ok' if text == p.read_text(encoding='utf-8') else 'mismatch'
    print(json.dumps({'file': remote, 'commit': (put.get('commit') or {}).get('sha'), 'verify': verdict}), flush=True)
