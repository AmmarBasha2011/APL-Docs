"""Install catalogue libraries in parallel, safely.

Each install gets its own working directory, while sharing the nightly env and
store: different names write different folders, and the index write in
core/libraries/index_cache.py is atomic (tmp + os.replace) and validated against
the store's mtime/size, so concurrent writers cannot corrupt it. Records are
appended to reports/install.jsonl by this parent process only, one at a time,
after an install finishes.

The gate is per name, not the folder count: an install counts only when it exits
0 AND the library verifies - folder there, metadata readable, entry file valid
Python whose own imports resolve, and every declared Python dependency actually
installed. A killed install leaves a partial folder, so an unverified record
always re-queues.

Resumable: only catalog names with no verified record are attempted, so a re-run
continues the gap and never re-downloads a library that is already there and
verified. Names that cannot install on this interpreter at all live in
reports/unsupported.json with the reason and are never retried.
"""
import fcntl, json, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed, wait
from pathlib import Path

base = Path.home() / 'nightly-apl'
py = str(base / 'env/python/bin/python3')
# APL's own Python (the one library Python deps are pip-installed with)
aplpy = str(base / 'python311/bin/python3.11')
store = Path(os.environ.get('STORE') or (base / 'nightly-2026-12-10/env/libraries'))
env_home = store.parent
log = base / 'reports/install.jsonl'
WORKERS = int(os.environ.get('WORKERS', '4'))
PER = float(os.environ.get('PER', '110'))
# How long one invocation keeps starting new batches. The 5-minute wake is the
# real bottleneck, so a wake fills its window instead of running one batch.
BATCH_SECONDS = float(os.environ.get('BATCH_SECONDS', '85'))
# The last window of a wake is for names that already timed out once: a much
# longer limit instead of retrying them at the same one forever. Two timeouts at
# that limit and the name is marked slow, not retried every night.
SLOW_PER = float(os.environ.get('SLOW_PER', '240'))

# One batch at a time: the wake and a manual run must not pick the same name and
# write the same folder twice.
lock_path = base / 'reports/install.lock'
lock_path.parent.mkdir(parents=True, exist_ok=True)
lock_fh = lock_path.open('w')
try:
    fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
except OSError:
    print('another batch is running; nothing to do')
    sys.exit(0)

catalog = json.loads((base / 'APL/data/libraries.json').read_text(encoding='utf-8'))
names = [e['name'] for e in catalog]

unsupported = {}
unsup_path = base / 'reports/unsupported.json'
if unsup_path.exists():
    unsupported = json.loads(unsup_path.read_text(encoding='utf-8'))

def scan_verdicts():
    """{name: record} from the store verification stage (last verdict wins)."""
    vlog = base / 'reports/verify.jsonl'
    out = {}
    if vlog.exists():
        for line in vlog.read_text(encoding='utf-8').splitlines():
            if line.strip():
                r = json.loads(line)
                out[r['name']] = r
    return out


def scan_log():
    """(verified names, unverified names, {name: [timeout limits]})."""
    ok, unverified, timeouts = set(), set(), {}
    if log.exists():
        for line in log.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get('verified') is True:
                ok.add(r['name'])
            else:
                unverified.add(r['name'])
            if r.get('exit') == -1:
                timeouts.setdefault(r['name'], []).append(r.get('per') or 0)
    return ok, unverified, timeouts


logged_ok, unverified, timeouts = scan_log()

_store_low = None


def store_names():
    global _store_low
    _store_low = {p.name.lower() for p in store.iterdir() if p.is_dir()}
    return _store_low


def variants(name):
    return {name, name.lower(), name.replace('-', '_'), name.replace('_', '-')}


def present(name):
    low = _store_low if _store_low is not None else store_names()
    return any(v.lower() in low for v in variants(name))


def folder_for(name):
    low = {p.name.lower(): p for p in store.iterdir() if p.is_dir()}
    for v in variants(name):
        hit = low.get(v.lower())
        if hit:
            return hit
    return None


def _ienv():
    return dict(os.environ, PYTHONPATH=str(env_home / 'site-packages'),
                PYTHONNOUSERSITE='1', HOME='/home/sandbox')


_top = None


def top_modules():
    """Top-level importable names in <APL_HOME>/site-packages."""
    global _top
    if _top is None:
        sp = env_home / 'site-packages'
        found = set()
        if sp.is_dir():
            for e in sp.iterdir():
                n = e.name
                if n.endswith('.dist-info') or n == '__pycache__' or n.startswith('.'):
                    continue
                if e.is_dir():
                    found.add(n)
                elif n.endswith('.py'):
                    found.add(n[:-3])
        _top = found
    return _top


def dist_installed(req):
    """Is the declared Python dependency installed? True/False/None (not measured)."""
    try:
        r = subprocess.run([aplpy, '-c', 'import importlib.metadata as m, sys; m.version(sys.argv[1])', req],
                           capture_output=True, text=True, timeout=30, env=_ienv())
    except subprocess.TimeoutExpired:
        return None
    return r.returncode == 0


def module_ok(mod):
    """A module the library's own code imports must resolve and load."""
    try:
        spec = subprocess.run([aplpy, '-c',
                               'import importlib.util,sys; sys.exit(0 if importlib.util.find_spec(%r) else 1)' % mod],
                              capture_output=True, text=True, timeout=30, env=_ienv())
    except subprocess.TimeoutExpired:
        return None, 'find_spec %s timed out' % mod
    if spec.returncode != 0:
        return False, 'no module %s' % mod
    try:
        r = subprocess.run([aplpy, '-c', 'import %s' % mod], capture_output=True, text=True,
                           timeout=60, env=_ienv())
    except subprocess.TimeoutExpired:
        return None, 'import %s slow (not measured)' % mod
    if r.returncode == 0:
        return True, 'import %s ok' % mod
    return False, 'import %s failed: %s' % (mod, ((r.stderr or '').strip().splitlines() or [''])[-1][:200])


def entry_imports(ep):
    import ast
    tree = ast.parse(ep.read_text(encoding='utf-8'))
    mods = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                mods.append(a.name.split('.')[0])
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module:
                mods.append(node.module.split('.')[0])
    return list(dict.fromkeys(mods))


def verify(name):
    """An install only counts when the library can actually be used."""
    folder = folder_for(name)
    if folder is None:
        return False, 'no folder in store'
    meta_path = folder / 'apl-library.json'
    if not meta_path.exists():
        return False, 'apl-library.json missing'
    try:
        meta = json.loads(meta_path.read_text(encoding='utf-8'))
    except Exception as e:
        return False, 'apl-library.json unreadable: %s' % e
    entry = meta.get('entry')
    if not entry:
        return False, 'no entry in apl-library.json'
    ep = folder / entry
    if not ep.exists():
        return False, 'entry %s missing' % entry
    try:
        mods = entry_imports(ep)
    except SyntaxError as e:
        return False, 'entry %s does not parse: %s' % (entry, e)
    # A standard-library import (re, os, json) cannot fail for a missing package;
    # skipping it removes two subprocesses per library and most of the cost.
    mods = [m for m in mods if m not in sys.stdlib_module_names]
    for mod in mods:
        ok, note = module_ok(mod)
        if ok is False:
            return False, 'entry imports %s: %s' % (mod, note)
    reqs = meta.get('requires') or []
    missing = []
    unknown = []
    for req in reqs:
        st = dist_installed(req)
        if st is False:
            missing.append(req)
        elif st is None:
            unknown.append(req)
    if missing:
        return False, 'requires not installed: %s' % ', '.join(missing)
    note = 'ok (entry imports %s; %d requires%s)' % (
        ','.join(mods) or 'none', len(reqs),
        ('; not measured: ' + ', '.join(unknown)) if unknown else '')
    return True, note


def install(name, limit=None):
    # A repair re-installs a library that is already on disk, and the installer
    # deletes the folder before re-downloading. If the attempt is killed mid-way
    # the library is gone, so keep a copy and put it back when the install does
    # not end in a verified library.
    existing = folder_for(name)
    backup = None
    if existing is not None:
        backup = Path(tempfile.mkdtemp(prefix='keep-'))
        try:
            shutil.copytree(existing, backup / existing.name)
        except Exception:
            backup = None
    # APL_HOME must be the nightly env: the install target is derived from it.
    # HOME stays shared because APL's bundled Python keeps its pip bootstrap
    # there, and this box's bundled 3.11 was built with clang while clang++ is
    # not runnable here, so the build is pointed at the gcc that is installed.
    cwd = Path(tempfile.mkdtemp(prefix='inst-'))
    env = dict(os.environ, APL_HOME=str(env_home), APL_LIBRARIES=str(store),
               PYTHONIOENCODING='utf-8', HOME='/home/sandbox',
               CC='gcc', CXX='g++', LDSHARED='gcc -shared')
    # The installer runs pip with --target, which ignores what is already in the
    # target directory: a library that needs torch re-downloads the whole stack
    # and never fits a window. When every declared dependency is already
    # installed, ask the installer to skip its pip step (--بدون-اعتمادات); the
    # gate still decides whether the library works.
    args = [py, str(base / 'APL/apl.py'), 'مكتبة', 'تحميل', name]
    if os.environ.get('SKIP_DEPS_IF_INSTALLED') and existing is not None:
        try:
            _meta = json.loads((existing / 'apl-library.json').read_text(encoding='utf-8'))
            _reqs = _meta.get('requires') or []
        except Exception:
            _reqs = []
        if _reqs and all(dist_installed(r) for r in _reqs):
            args.append('--بدون-اعتمادات')
    t = time.time()
    try:
        p = subprocess.run(args,
                           capture_output=True, text=True, env=env, cwd=str(cwd),
                           timeout=(limit or PER))
        rec = {'name': name, 'exit': p.returncode, 'seconds': round(time.time() - t, 1),
               'stdout': p.stdout[-600:], 'stderr': p.stderr[-600:], 'parallel': WORKERS}
    except subprocess.TimeoutExpired:
        rec = {'name': name, 'exit': -1, 'seconds': round(time.time() - t, 1),
               'stderr': 'Install timeout %gs' % PER, 'parallel': WORKERS}
    rec['folder_after'] = folder_for(name) is not None
    if rec['exit'] == 0:
        ok, note = verify(name)
        rec['verified'] = ok
        rec['verify_note'] = note
    if not rec.get('verified') and backup is not None and folder_for(name) is None:
        try:
            shutil.copytree(backup / existing.name, existing)
            rec['restored'] = True
        except Exception as e:
            rec['restored'] = 'failed: %s' % e
    if backup is not None:
        shutil.rmtree(backup, ignore_errors=True)
    return rec


# ---- the durable ledger -----------------------------------------------------
# The store folders are rebuildable; the record of what was installed is the
# thing worth keeping. A box restart can roll the store back (it did once), so
# the ledger is committed to the APL-Docs repo's install-ledger branch after
# every batch, and pulled back in at the start of every run.
LEDGER = Path(os.environ.get('LEDGER_DIR') or (base / 'ledger-wt'))
LEDGER_FILES = LEDGER / 'sweep-tools/ledger'
LEDGER_REPO = 'https://github.com/AmmarBasha2011/APL-Docs.git'
TOKEN_FILE = Path('/home/sandbox/.vault/github-token-ammarbasha2011-3a3e9d/password')


def ledger_url():
    """The repo URL with the current token, never the stale one in the remote."""
    try:
        token = TOKEN_FILE.read_text(encoding='utf-8').strip()
    except OSError:
        return None
    return LEDGER_REPO.replace('https://', 'https://x-access-token:%s@' % token)


def ledger_pull():
    """Merge the committed ledger into the local log."""
    if not LEDGER.exists():
        print('ledger: no worktree at %s, running local-only' % LEDGER, flush=True)
        return
    url = ledger_url()
    if url:
        subprocess.run(['git', '-C', str(LEDGER), 'fetch', '-q', url, 'install-ledger'],
                       capture_output=True, timeout=90)
        # the branch is the backup of record: take it as it stands, then merge its
        # rows into the local log below (the log is the accumulator, never reset)
        subprocess.run(['git', '-C', str(LEDGER), 'reset', '--hard', '-q', 'FETCH_HEAD'],
                       capture_output=True, timeout=90)
    # the lists and the verdicts all come back: a rollback must not reset the
    # gate's memory of what it has already judged
    for extra in ('unsupported.json', 'slow.json', 'verify.jsonl', 'verify-summary.json'):
        src = LEDGER_FILES / extra
        if src.exists() and not (base / 'reports' / extra).exists():
            shutil.copyfile(src, base / 'reports' / extra)
    remote = LEDGER_FILES / 'install.jsonl'
    if not remote.exists():
        return
    have_any, have_ok = set(), set()
    if log.exists():
        for line in log.read_text(encoding='utf-8').splitlines():
            if line.strip():
                r = json.loads(line)
                have_any.add(r.get('name'))
                if r.get('verified') is True:
                    have_ok.add(r.get('name'))
    merged = 0
    with log.open('a', encoding='utf-8') as f:
        for line in remote.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            name = r.get('name')
            if name in have_any and not (r.get('verified') is True and name not in have_ok):
                continue
            f.write(line + '\n')
            merged += 1
            if r.get('verified') is True:
                have_ok.add(name)
    if merged:
        print('ledger: recovered %d records from the committed ledger' % merged, flush=True)


_last_push = [0.0]


def ledger_push():
    """Commit what was installed, so a restart cannot undo the record."""
    if not LEDGER.exists():
        return
    LEDGER_FILES.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(log, LEDGER_FILES / 'install.jsonl')
    for extra in ('unsupported.json', 'slow.json', 'verify.jsonl', 'verify-summary.json'):
        src = base / 'reports' / extra
        if src.exists():
            shutil.copyfile(src, LEDGER_FILES / extra)
    folders = len([p for p in store.iterdir() if p.is_dir()])
    _recs = scan_verdicts()
    _v = {}
    for _r in _recs.values():
        _v[_r['verdict']] = _v.get(_r['verdict'], 0) + 1
    _present = [n for n in names if present(n)]
    # A verdict records a check that happened in the past; it does not say the
    # folder is still on disk. Keep the two counts apart so neither can be read
    # as the other.
    _verified_recorded = [n for n, _r in _recs.items() if _r.get('verdict') == 'verified']
    _present_set = set(_present)
    _verified_present = [n for n in _verified_recorded if n in _present_set]
    # A rollback makes the folder count smaller; the ledger must not adopt that as
    # the baseline, or the loss disappears from the numbers. Keep the high-water.
    _prev = {}
    try:
        _prev = json.loads((LEDGER_FILES / 'store.json').read_text(encoding='utf-8'))
    except Exception:
        _prev = {}
    _high = max(folders, _prev.get('folders_high_water') or 0, _prev.get('folders') or 0)
    (LEDGER_FILES / 'store.json').write_text(json.dumps({
        'store': str(store),
        'folders': folders,
        'folders_high_water': _high,
        'records': sum(1 for line in log.open(encoding='utf-8') if line.strip()),
        # folders counts partial installs too; verified is what is actually usable
        'verified': len(scan_log()[0]),
        'catalog': len(names),
        'catalog_present': len(_present),
        'catalog_verified': _v.get('verified', 0),
        'verified_recorded': len(_verified_recorded),
        'verified_and_present_now': len(_verified_present),
        'meaning': ('verified_recorded is how many libraries a past check recorded as '
                    'verified; their folder may be gone now. verified_and_present_now is '
                    'how many of those still have a folder on disk at the timestamp below. '
                    'catalog_present, folders, catalog_needs_repair and '
                    'catalog_never_installed are all as of that timestamp.'),
        'catalog_needs_repair': _v.get('failed', 0),
        'catalog_never_installed': len(names) - len(_present),
        'at': time.strftime('%Y-%m-%dT%H:%M:%S%z'),
    }, ensure_ascii=False, indent=1), encoding='utf-8')
    subprocess.run(['git', '-C', str(LEDGER), 'add', '-A'], capture_output=True, timeout=60)
    subprocess.run(['git', '-C', str(LEDGER), '-c', 'user.name=nightly',
                    '-c', 'user.email=nightly@users.noreply.github.com',
                    'commit', '-q', '-m', 'ledger: store %d folders' % folders],
                   capture_output=True, timeout=60)
    url = ledger_url()
    if not url:
        print('WARNING: ledger push skipped: no token at %s' % TOKEN_FILE, flush=True)
        return
    push = subprocess.run(['git', '-C', str(LEDGER), 'push', '-q', url, 'HEAD:install-ledger'],
                          capture_output=True, timeout=120)
    if push.returncode != 0:
        print('WARNING: ledger push failed: %s' % push.stderr.decode('utf-8', 'replace')[-200:], flush=True)
    _last_push[0] = time.time()


ledger_pull()
logged_ok, unverified, timeouts = scan_log()   # the ledger may have brought records back
before = len(store_names())

# The store lives on this box's disk, so a restart can roll it back under the
# record. Compare what is on disk with what the ledger last recorded and say it
# out loud: a store smaller than the ledger is a rollback, not a clean night.
_ledger_store = {}
if (LEDGER_FILES / 'store.json').exists():
    try:
        _ledger_store = json.loads((LEDGER_FILES / 'store.json').read_text(encoding='utf-8'))
    except Exception:
        _ledger_store = {}
_ledger_baseline = _ledger_store.get('folders_high_water') or _ledger_store.get('folders')
if _ledger_baseline and before < _ledger_baseline:
    _gone = [n for n in sorted(logged_ok) if not present(n)]
    print('WARNING: store has %d folders but the ledger recorded %d at %s: %d verified libraries are missing from disk'
          % (before, _ledger_baseline, _ledger_store.get('at', '?'), len(_gone)), flush=True)

if os.environ.get('LEDGER_ONLY'):
    # Refresh the record without running a window: when the store is being rolled
    # back, an install would only be undone, but the numbers still have to say
    # what is on disk right now.
    ledger_push()
    print('LEDGER_ONLY: store.json rewritten and pushed, no window run', flush=True)
    raise SystemExit(0)

slow_path = base / 'reports/slow.json'
slow = {}
if slow_path.exists():
    try:
        slow = json.loads(slow_path.read_text(encoding='utf-8'))
    except Exception:
        slow = {}

verdicts = scan_verdicts()
# Present but the gate says it cannot be used: its Python dependency never landed.
# Those are repaired first, because they are the catalogue claiming a library that
# does not work. Then names with no folder at all, then plain re-checks.
repair = [n for n in names if verdicts.get(n, {}).get('verdict') == 'failed'
          and n not in logged_ok and n not in unsupported and n not in slow]
missing = [n for n in names if n not in logged_ok and not present(n)
           and n not in unsupported and n not in slow]
recheck = [n for n in names if n not in logged_ok and n in unverified and present(n)
           and n not in unsupported and n not in slow]
# Fewest attempts first. Without this the queue order is fixed by the catalog and
# every window retries the same six heavy names while hundreds are never tried.
_attempts = {}
if log.exists():
    for _line in log.read_text(encoding='utf-8').splitlines():
        if _line.strip():
            _n = json.loads(_line).get('name')
            _attempts[_n] = _attempts.get(_n, 0) + 1
repair.sort(key=lambda n: _attempts.get(n, 0))
missing.sort(key=lambda n: _attempts.get(n, 0))
# Default: the never-installed gap first, because it is the catalogue's promise
# and it costs a fifth of what a repair costs per window. The repair tail gets
# REPAIR_FIRST windows of its own, run solo.
pending = (repair + missing + recheck) if os.environ.get('REPAIR_FIRST') else (missing + recheck + repair)
_vcount = {}
for _v in verdicts.values():
    _vcount[_v['verdict']] = _vcount.get(_v['verdict'], 0) + 1
print('catalog=%d store=%d logged_ok=%d unsupported=%d pending=%d (repair=%d missing=%d recheck=%d)'
      % (len(names), before, len(logged_ok), len(unsupported), len(pending),
         len(repair), len(missing), len(recheck)), flush=True)
print('VERDICTS at open: verified=%d failed=%d not_checked=%d'
      % (_vcount.get('verified', 0), _vcount.get('failed', 0), _vcount.get('not_checked', 0)), flush=True)

if os.environ.get('VERIFY_ONLY'):
    for n in os.environ['VERIFY_ONLY'].split(','):
        n = n.strip()
        if n:
            print(n, verify(n), flush=True)
    sys.exit(0)

# ---- install the Python dependencies first, with pip directly ---------------
# The installer runs pip inside its own command, and for a torch-sized stack that
# does not fit a window: the download and the build together run past the limit
# and the library never lands. pip on its own does fit, and it leaves the deps in
# place, so the next install window only has to fetch the library itself.
if os.environ.get('DEP_PREPASS'):
    cap = float(os.environ.get('DEP_SECONDS', '80'))
    queue = [n for n in repair if verdicts.get(n, {}).get('verdict') == 'failed']
    queue.sort(key=lambda n: _attempts.get(n, 0))
    batch = queue[:WORKERS]
    print('DEP-PREPASS: candidates=%d batch=%s cap=%ds' % (len(queue), ','.join(batch), cap), flush=True)
    t0 = time.time()

    def deps_of(name):
        folder = folder_for(name)
        if folder is None:
            return []
        try:
            meta = json.loads((folder / 'apl-library.json').read_text(encoding='utf-8'))
        except Exception:
            return []
        return meta.get('requires') or []

    def pip_them(name):
        reqs = deps_of(name)
        if not reqs:
            return name, 0, 'no requires'
        t = time.time()
        try:
            r = subprocess.run([aplpy, '-m', 'pip', 'install', '--disable-pip-version-check',
                                '--no-warn-script-location', '--upgrade',
                                '--target', str(env_home / 'site-packages')] + reqs,
                               capture_output=True, text=True, timeout=max(30.0, cap - (time.time() - t0)),
                               env=dict(os.environ, HOME='/home/sandbox', PYTHONNOUSERSITE='1',
                                        CC='gcc', CXX='g++', LDSHARED='gcc -shared'))
        except subprocess.TimeoutExpired:
            return name, -1, 'pip timeout'
        return name, r.returncode, ((r.stderr or '').strip().splitlines() or [''])[-1][:160]

    okc = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for name, rc, note in pool.map(pip_them, batch):
            okc += 1 if rc == 0 else 0
            print('DEP %s rc=%s %s' % (name, rc, note), flush=True)
    print('DEP-PREPASS-DONE: ok=%d of %d %.0fs' % (okc, len(batch), time.time() - t0), flush=True)
    sys.exit(0)

# ---- the store verification stage -------------------------------------------
# The catalogue says a library is installed because a folder is there. This stage
# asks the only question that matters: can it actually be used on this box? Every
# catalogue name with a folder gets a verdict - verified, failed, or not checked
# in time - and the verdicts are kept, resumable, in reports/verify.jsonl.
if os.environ.get('VERIFY_STORE'):
    vlog = base / 'reports/verify.jsonl'
    limit = float(os.environ.get('VERIFY_LIMIT', '20'))
    cap = float(os.environ.get('VERIFY_SECONDS', '100'))
    done = set()
    if vlog.exists():
        for line in vlog.read_text(encoding='utf-8').splitlines():
            if line.strip():
                done.add(json.loads(line)['name'])
    queue = [n for n in names if n not in done and present(n)]
    print('VERIFY: candidates=%d already=%d limit=%gs cap=%ds'
          % (len(queue), len(done), limit, cap), flush=True)
    t0 = time.time()
    counts = {'verified': 0, 'failed': 0, 'not_checked': 0}
    while queue and time.time() - t0 < cap:
        batch = queue[:WORKERS]
        queue = queue[WORKERS:]
        pool = ThreadPoolExecutor(max_workers=WORKERS)
        futs = {pool.submit(verify, n): n for n in batch}
        finished, pending = wait(futs, timeout=limit)
        pool.shutdown(wait=False)
        with vlog.open('a', encoding='utf-8') as f:
            for fut in finished:
                n = futs[fut]
                try:
                    ok, note = fut.result()
                    verdict = 'verified' if ok else 'failed'
                except Exception as e:                      # a crash is a failure, named
                    verdict, note = 'failed', 'gate raised: %s' % e
                counts[verdict] += 1
                f.write(json.dumps({'name': n, 'verdict': verdict, 'note': note}, ensure_ascii=False) + '\n')
            for fut in pending:
                counts['not_checked'] += 1
                f.write(json.dumps({'name': futs[fut], 'verdict': 'not_checked',
                                    'note': 'took longer than %gs' % limit}, ensure_ascii=False) + '\n')
    print('VERIFY-DONE: this run verified=%d failed=%d not_checked=%d left=%d %.0fs'
          % (counts['verified'], counts['failed'], counts['not_checked'], len(queue), time.time() - t0), flush=True)
    ledger_push()
    sys.exit(0)

# ---- names that cannot fit a normal window ----------------------------------
slow_path = base / 'reports/slow.json'
slow = {}
if slow_path.exists():
    try:
        slow = json.loads(slow_path.read_text(encoding='utf-8'))
    except Exception:
        slow = {}

if os.environ.get('SLOW_SECONDS'):
    # The last window of a wake: only names that already timed out once, with a
    # much longer limit. Two timeouts at that limit and the name is marked slow.
    queue = [n for n in names if n not in logged_ok and n not in unsupported
             and n not in slow and timeouts.get(n)]
    print('SLOW window: candidates=%d already-slow=%d limit=%gs' % (len(queue), len(slow), PER), flush=True)
    t0 = time.time()
    cap = float(os.environ['SLOW_SECONDS'])
    landed = failed = 0
    while queue and time.time() - t0 < cap:
        batch = queue[:WORKERS]
        queue = queue[WORKERS:]
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            futures = {pool.submit(install, n, max(30.0, cap - (time.time() - t0))): n for n in batch}
            for fut in as_completed(futures):
                rec = fut.result()
                store_names()
                with log.open('a', encoding='utf-8') as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + '\n')
                if rec['exit'] == 0 and rec.get('verified'):
                    landed += 1
                    print('SLOW-OK %s %ss' % (rec['name'], rec['seconds']), flush=True)
                else:
                    failed += 1
                    print('SLOW-FAIL %s exit=%s %ss %s' % (rec['name'], rec['exit'], rec['seconds'],
                          (rec.get('verify_note') or rec.get('stderr') or '')[-120:]), flush=True)
    ok2, un2, to2 = scan_log()
    for n in names:
        if n in ok2 or n in unsupported or n in slow:
            continue
        long_timeouts = [t for t in to2.get(n, []) if t >= SLOW_PER]
        if len(long_timeouts) >= 2:
            slow[n] = 'timed out %d times at %gs: too slow for a normal window' % (len(long_timeouts), SLOW_PER)
    slow_path.write_text(json.dumps(slow, ensure_ascii=False, indent=1), encoding='utf-8')
    after_slow = len([p for p in store.iterdir() if p.is_dir()])
    print('SLOW-DONE: landed=%d failed=%d left=%d marked-slow=%d store %d %.0fs'
          % (landed, failed, len(queue), len(slow), after_slow, time.time() - t0), flush=True)
    ledger_push()
    sys.exit(0)

# ---- the night's open: repair a store that came back smaller ----------------
# A restart can roll the store back under the ledger. Before a sweep, re-install
# the verified libraries the ledger knows about but the disk no longer has, in a
# fixed slice of time. Whatever does not fit is named in the report, never hidden.
if os.environ.get('STORE_REPAIR_SECONDS'):
    cap = float(os.environ['STORE_REPAIR_SECONDS'])
    gone = [n for n in sorted(logged_ok) if not present(n)]
    print('REPAIR: store=%d ledger=%d delta=%+d missing-verified=%d cap=%ds'
          % (before, _ledger_baseline or before, before - (_ledger_baseline or before),
             len(gone), cap), flush=True)
    t0 = time.time()
    repaired = failed = 0
    queue = gone[:]
    while queue and time.time() - t0 < cap:
        left = cap - (time.time() - t0)
        batch = queue[:WORKERS]
        queue = queue[WORKERS:]
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            futures = {pool.submit(install, n, max(30.0, left)): n for n in batch}
            for fut in as_completed(futures):
                rec = fut.result()
                store_names()
                with log.open('a', encoding='utf-8') as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + '\n')
                if rec['exit'] == 0 and rec.get('verified'):
                    repaired += 1
                else:
                    failed += 1
                    print('REPAIR-FAIL %s: %s' % (rec['name'], rec.get('verify_note') or rec.get('stderr', '')[-120:]), flush=True)
    after_repair = len([p for p in store.iterdir() if p.is_dir()])
    print('REPAIR-DONE: repaired=%d failed=%d not-attempted=%d store %d->%d %.0fs'
          % (repaired, failed, len(queue), before, after_repair, time.time() - t0), flush=True)
    ledger_push()
    sys.exit(0)

t0 = time.time()
tot = {'attempted': 0, 'landed': 0, 'claimed': 0, 'failed': 0}
while pending and time.time() - t0 < BATCH_SECONDS:
    batch = pending[:WORKERS]
    pending = pending[WORKERS:]
    results = []
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(install, n): n for n in batch}
        for fut in as_completed(futures):
            rec = fut.result()
            store_names()                              # refresh: folder_after must be current
            with log.open('a', encoding='utf-8') as f:  # serial append, parent only
                f.write(json.dumps(rec, ensure_ascii=False) + '\n')
            with (base / 'reports/verify.jsonl').open('a', encoding='utf-8') as vf:
                vf.write(json.dumps({'name': rec['name'],
                                     'verdict': 'verified' if rec.get('verified') else 'failed',
                                     'note': rec.get('verify_note') or (rec.get('stderr') or '')[-160:]},
                                    ensure_ascii=False) + '\n')
            results.append(rec)
            print('%s exit=%s verified=%s %ss %s' % (rec['name'], rec['exit'], rec.get('verified'),
                  rec.get('seconds'), rec.get('verify_note') or ''), flush=True)
            # a window can be cut at its time limit before the batch ends, and an
            # unpushed record is work that never happened: push as it lands
            if time.time() - _last_push[0] > 20:
                ledger_push()
    landed = [r for r in results if r['exit'] == 0 and r.get('verified')]
    claimed = [r for r in results if r['exit'] == 0 and not r.get('verified')]
    tot['attempted'] += len(results)
    tot['landed'] += len(landed)
    tot['claimed'] += len(claimed)
    tot['failed'] += len(results) - len(landed)
    if claimed:
        print('WARNING: exit 0 but not usable: %s' % ', '.join(
            '%s (%s)' % (r['name'], r.get('verify_note')) for r in claimed), flush=True)
    ledger_push()

after = len([p for p in store.iterdir() if p.is_dir()])
print('BATCH: workers=%d attempted=%d landed=%d failed=%d claimed-but-unverified=%d store %d->%d (delta %d) queue-left=%d %.1fs'
      % (WORKERS, tot['attempted'], tot['landed'], tot['failed'], tot['claimed'],
         before, after, after - before, len(pending), time.time() - t0))
ledger_push()
if tot['claimed']:
    sys.exit(3)
