import base64, json, urllib.request
from pathlib import Path
REPO='AmmarBasha2011/APL-Docs'; BRANCH='sweep-2026-12-20'; NIGHT='2026-12-20'
token=Path('/home/sandbox/.vault/github-token-ammarbasha2011-3a3e9d/password').read_text().strip()
def get(p):
    u=f'https://api.github.com/repos/{REPO}/contents/{p}?ref={BRANCH}'
    r=urllib.request.Request(u,headers={'Authorization':f'Bearer {token}','Accept':'application/vnd.github+json','User-Agent':'apl'})
    with urllib.request.urlopen(r,timeout=30) as f: return json.loads(f.read().decode())
out=Path.home()/'nightly-apl'/'reports'
for remote,local in [(f'sweep/{NIGHT}/rows.jsonl',f'sweep-{NIGHT}.jsonl'),(f'sweep/{NIGHT}/night.json',f'night-{NIGHT}.json')]:
    t=base64.b64decode(get(remote)['content']).decode('utf-8'); (out/local).write_text(t,encoding='utf-8')
    print(local,len([l for l in t.splitlines() if l.strip()]))
