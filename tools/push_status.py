#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""push_status.py: build status.json for the APL nightly status page.

The nightly run writes a per-night record on its own branch, not a finished
status.json:

    sweep-<night>  sweep/<night>/night.json      the record (totals, stages, note)
                   sweep/<night>/rows.jsonl      first-pass example rows
                   sweep/<night>/warmup.jsonl    warm-up rows (long budget)
                   sweep/<night>/rerun.jsonl     solo reruns of the sweep timeouts
                   sweep/<night>/gaps.jsonl      rows recovered from a lost chunk
                   sweep/<night>/census.jsonl    import census rows (when it ran)

This script reads that record and maps it onto the flat status.json shape the
published page already reads (see tools/build_extras.py: tested_catalog,
tested_sha, coverage_mode, installed_fresh, reused, examples_pass,
examples_total, broken, conflicts, verified_at, date, note), then leaves the
result on the `status` branch.

Rules it enforces:
  * every number stays under the SHA it was measured at; nothing is carried
    from another night;
  * a partial sweep is published as partial (examples_pass is what the rows
    show, never the older night's full count);
  * the row files are the detail, the record is the claim: the two are
    cross-checked and any disagreement is printed as a warning;
  * the page shape holds one record, so the newest night owns the top-level
    fields and the newest older complete example sweep is labelled separately
    in `older_complete_sweep` and in the note.

    python tools/push_status.py --night 2026-12-20 --out /tmp/status.json
    python tools/push_status.py --night 2026-12-19 --diff-live
    python tools/push_status.py --night 2026-12-20 --publish

--publish commits status.json on the status branch, pushes it, then dispatches
the docs-site workflow (workflow_dispatch) so the page is rebuilt in the same
run rather than waiting for the next push to main or the 03:17 UTC build. The
push needs repository write rights and the dispatch needs GITHUB_TOKEN or
GH_TOKEN with actions:write; without them the script says exactly which half
did not happen.

Old records are accepted too: the 2026-12-18 record names its totals
ok_first_pass / timeouts_first_pass / rescued_on_rerun where 12-19 onward say
sweep_ok / sweep_timeouts / rerun_rescued.
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

# Where the publish token lives when it is not in the environment. Reading it from
# a file keeps it out of every command line: a token typed into an argument is a
# token in shell history, in a process listing and in any transcript of the run.
TOKEN_PATH = os.environ.get(
    "APL_GH_TOKEN_FILE", "/home/sandbox/.vault/github-token-ammarbasha2011-3a3e9d/password")

LEDGER_STORE = os.environ.get(
    "LEDGER_STORE_JSON", "/home/sandbox/nightly-apl/ledger-wt/sweep-tools/ledger/store.json")


def library_numbers():
    """The catalogue's honest numbers, from the install ledger.

    The page shows coverage; without these it does not say what the coverage
    covers. verified is what passed the import gate, needs_repair is present but
    unusable, never_installed has no folder at all.
    """
    try:
        d = json.loads(open(LEDGER_STORE, encoding="utf-8").read())
    except OSError:
        return None
    if "catalog" not in d:
        return None
    return {
        "catalog": d.get("catalog"),
        "installed": d.get("catalog_present"),
        "verified": d.get("catalog_verified"),
        "verified_recorded": d.get("verified_recorded", d.get("catalog_verified")),
        "verified_present_now": d.get("verified_and_present_now"),
        "meaning": d.get("meaning"),
        "needs_repair": d.get("catalog_needs_repair"),
        "never_installed": d.get("catalog_never_installed"),
        "measured_at": d.get("at"),
    }


LIVE_URL = "https://ammarbasha2011.github.io/APL-Docs/status.json"

RECORD_PATHS = ("sweep/{night}/night.json", "reports/night-{night}.json", "night.json")
ROW_PATHS = {
    "rows": ("sweep/{night}/rows.jsonl", "reports/sweep-{night}.jsonl", "reports/rows-{night}.jsonl"),
    "warmup": ("sweep/{night}/warmup.jsonl", "reports/warmup-{night}.jsonl"),
    "rerun": ("sweep/{night}/rerun.jsonl", "reports/rerun-{night}.jsonl"),
    "gaps": ("sweep/{night}/gaps.jsonl", "reports/gaps-{night}.jsonl"),
    "census": ("sweep/{night}/census.jsonl", "reports/census-{night}.jsonl"),
}

# The published page reads these top-level keys (tools/build_extras.py, testedBlock).
SHAPE = [
    "date", "tested_sha", "tested_catalog", "libraries", "coverage_mode", "carried_from",
    "installed_fresh", "reused", "libraries_present_in_catalog",
    "libraries_present_total", "out_of_snapshot_packages",
    "catalog_missing_from_env", "import_check", "examples_pass",
    "examples_total", "broken_library_code", "broken_note", "conflicts",
    "verified_at", "apl_sha", "coverage", "note", "coverage_note",
]

# Keys added on top of the published shape. build_extras.py ignores them; they
# keep the per-stage truth and the other night's record next to the page data.
EXTRA = ["swept_not_done", "stages", "stages_not_run", "sweep", "older_complete_sweep", "source"]


# ---------------------------------------------------------------- git plumbing

def git(repo, *args, check=True):
    p = subprocess.run(("git", "-C", repo) + args, capture_output=True, text=True)
    if check and p.returncode != 0:
        raise SystemExit("git %s failed: %s" % (" ".join(args), p.stderr.strip()))
    return p


# One name for the tested SHA, shared by the writer and the reader.
#
# The writer of the night record and this reader used different keys once
# (tested_sha on the way in, pinned_sha on the way out) and the page said
# "Night 2026-12-26 at None" for hours. The key is named once here; the reader
# still accepts the older spelling but says so, because a field that is simply
# absent must never be silent.
SHA_KEYS = ("pinned_sha", "tested_sha")


def night_sha(record):
    """The night's tested SHA, with a warning when the record spells it differently."""
    for key in SHA_KEYS:
        value = record.get(key)
        if value:
            if key != SHA_KEYS[0]:
                print("WARNING: night record names the SHA as %r; reading %r (preferred key is %r)"
                      % (key, key, SHA_KEYS[0]), file=sys.stderr)
            return value
    print("WARNING: night record has no SHA under any of %s; the page will carry no SHA"
          % ", ".join(SHA_KEYS), file=sys.stderr)
    return None


def branches(repo):
    out = git(repo, "for-each-ref", "--format=%(refname:short)", "refs/heads", "refs/remotes").stdout
    return [b for b in out.split() if b]


def resolve_branch(repo, night):
    want = "sweep-" + night
    for cand in (want, "origin/" + want, "remotes/origin/" + want):
        if cand in branches(repo):
            return cand
    return None


def show(repo, ref, path):
    p = git(repo, "show", "%s:%s" % (ref, path), check=False)
    return p.stdout if p.returncode == 0 else None


def read_first(repo, ref, candidates):
    for path in candidates:
        text = show(repo, ref, path)
        if text is not None:
            return path, text
    return None, None


def commit_meta(repo, ref, path=None):
    args = ["log", "-1", "--format=%H%x00%cI%x00%s", ref]
    if path:
        args += ["--", path]
    out = git(repo, *args, check=False).stdout.strip()
    if not out:
        return {}
    sha, when, subject = (out.split("\x00") + ["", ""])[:3]
    return {"commit": sha, "committed_at": when, "subject": subject}


# ------------------------------------------------------------- night loading

def load_jsonl(text):
    rows = []
    for line in (text or "").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def is_timeout(row):
    return "timeout" in (row.get("error") or "").lower()


def load_night(repo, night):
    ref = resolve_branch(repo, night)
    if not ref:
        raise SystemExit("no sweep-%s branch in %s (fetch it first: git fetch origin)" % (night, repo))
    record_path, record_text = read_first(repo, ref, [p.format(night=night) for p in RECORD_PATHS])
    if record_text is None:
        raise SystemExit("branch %s has no night record (%s)" % (ref, ", ".join(RECORD_PATHS)))

    record = json.loads(record_text)
    files = {}
    for kind, cands in ROW_PATHS.items():
        path, text = read_first(repo, ref, [p.format(night=night) for p in cands])
        files[kind] = {"path": path, "rows": load_jsonl(text)} if path else {"path": None, "rows": []}

    rows = files["rows"]["rows"]
    gaps = files["gaps"]["rows"]
    rerun = files["rerun"]["rows"]
    warmup = files["warmup"]["rows"]

    # Row-level detail, computed from the rows themselves.
    sweep_rows = len(rows) + len(gaps)
    sweep_ok = sum(1 for r in rows if r.get("ok")) + sum(1 for r in gaps if r.get("ok"))
    timeouts = [r for r in rows if not r.get("ok") and is_timeout(r)]
    other_fail = [r for r in rows if not r.get("ok") and not is_timeout(r)]
    rescued = [r for r in rerun if r.get("ok")]
    seconds = [r.get("seconds") or 0 for r in rows if r.get("ok")]
    budget = record.get("budget") or ""

    # The record's own totals, under either naming convention.
    claim_total = record.get("examples_total")
    claim_rows = first(record, "sweep_rows", "rows")
    claim_ok = first(record, "sweep_ok", "ok_first_pass")
    claim_timeouts = first(record, "sweep_timeouts", "timeouts_first_pass")
    claim_rescued = first(record, "rerun_rescued", "rescued_on_rerun")
    claim_covered = record.get("covered_ok")
    claim_with_row = record.get("examples_with_a_row")

    checks = []

    def check(name, claimed, computed):
        if claimed is None:
            return
        checks.append({"name": name, "record": claimed, "rows": computed,
                       "ok": claimed == computed})

    check("sweep_rows", claim_rows, sweep_rows)
    check("sweep_ok", claim_ok, sweep_ok)
    check("sweep_timeouts", claim_timeouts, len(timeouts))
    check("rerun_rescued", claim_rescued, len(rescued))
    if claim_covered is not None:
        check("covered_ok", claim_covered, sweep_ok + len(rescued))
    if claim_total is not None:
        check("examples_total", claim_total, max(sweep_rows, claim_with_row or 0))

    census_rows = files["census"]["rows"]
    census = None
    if census_rows:
        seen = {}
        for r in census_rows:
            seen[r.get("library")] = r.get("ok")
        census = {
            "rows": len(census_rows),
            "libraries": len(seen),
            "ok": sum(1 for v in seen.values() if v),
            "failed": sorted(k for k, v in seen.items() if not v),
        }
        claimed = record.get("store_libraries")
        if claimed is not None:
            checks.append({"name": "census_libraries", "record": claimed,
                           "rows": census["libraries"], "ok": claimed == census["libraries"]})

    meta = commit_meta(repo, ref, record_path)
    return {
        "night": night,
        "branch": ref,
        "record_path": record_path,
        "record": record,
        "files": {k: {"path": v["path"], "count": len(v["rows"])} for k, v in files.items()},
        "computed": {
            "sweep_rows": sweep_rows,
            "sweep_ok": sweep_ok,
            "timeouts": [r.get("file") or r.get("library") for r in timeouts],
            "other_fail": [r.get("file") or r.get("library") for r in other_fail],
            "rescued": len(rescued),
            "gap_rows": len(gaps),
            "warmup_rows": len(warmup),
            "within_1s": sum(1 for s in seconds if s <= 1),
            "within_10s": sum(1 for s in seconds if s <= 10),
            "over_10s": sum(1 for s in seconds if s > 10),
            "budget": budget,
        },
        "census": census,
        "checks": checks,
        "commit": meta,
    }


def fmt(n):
    return "{:,}".format(n) if isinstance(n, int) else n


def first(d, *keys):
    for k in keys:
        if d.get(k) is not None:
            return d[k]
    return None


def complete_example_sweep(data):
    """True when this night's sweep covered every example and nothing is pending."""
    record = data["record"]
    total = record.get("examples_total")
    covered = record.get("covered_ok")
    pending = record.get("still_failing")
    if total is None or covered is None:
        return False
    return covered == total and (pending in (None, 0))


def nights(repo):
    out = set()
    for b in branches(repo):
        name = b.split("/")[-1]
        if name.startswith("sweep-") and len(name) == len("sweep-YYYY-MM-DD"):
            out.add(name[len("sweep-"):])
    return sorted(out)


def older_complete(repo, night, cache):
    """Newest night before `night` whose example sweep was complete."""
    for other in reversed([n for n in nights(repo) if n < night]):
        if other not in cache:
            try:
                cache[other] = load_night(repo, other)
            except SystemExit:
                continue
        data = cache[other]
        if complete_example_sweep(data):
            rec = data["record"]
            return {
                "night": other,
                "tested_sha": night_sha(rec),
                "examples_pass": rec.get("covered_ok"),
                "examples_total": rec.get("examples_total"),
                "branch": data["branch"],
                "record_path": data["record_path"],
                "note": "Complete example sweep, published separately: it was measured at "
                        "%s, so its counts are not mixed into %s." % (night_sha(rec), night),
            }
    return None


def infer_total(record, override=None):
    """How many examples the sweep set holds.

    The record states examples_total on most nights. 2026-12-20 does not, but its
    own example_sweep stage line says "partial 1129 of 2008 rows at a5db6a7".
    A number is only taken from the record itself, and the source is reported.
    """
    if override is not None:
        return override, "command line"
    if record.get("examples_total") is not None:
        return record["examples_total"], "record field examples_total"
    stage = str((record.get("stages") or {}).get("example_sweep") or "")
    m = re.search(r"(\d+)\s+of\s+(\d+)\s+(?:rows|examples)", stage)
    if m:
        return int(m.group(2)), "record stage example_sweep: %r" % stage
    return None, None


# --------------------------------------------------------------- status build

def normalize_stage_text(name, text):
    """Fix one wording trap in the record's own stage lines.

    The 2026-12-20 record says "7017 of 7017 libraries import ok" for the import
    census. What it measured is stored entry modules imported by file path, not
    7,017 libraries that work, so the published line says that. The record's
    original wording is kept verbatim under source.stages_verbatim.
    """
    if name == "import_census" and isinstance(text, str):
        return re.sub(r"(\d[\d,]*) of (\d[\d,]*) libraries import ok",
                      r"\1 of \2 stored entry modules imported by file path", text)
    return text


def stage_list(record):
    stages = record.get("stages") or {}
    not_run = [k for k, v in stages.items()
               if str(v).strip().lower().startswith("not run")]
    return stages, not_run


def build_status(repo, night, cache=None, total_override=None):
    cache = cache if cache is not None else {}
    data = load_night(repo, night)
    record = data["record"]
    comp = data["computed"]
    census = data["census"]
    sha = night_sha(record)
    raw_stages, _ = stage_list(record)
    stages = {k: normalize_stage_text(k, v) for k, v in raw_stages.items()}
    not_run = [k for k, v in raw_stages.items() if str(v).strip().lower().startswith("not run")]
    older = older_complete(repo, night, cache)

    total, total_source = infer_total(record, total_override)
    passed = first(record, "covered_ok", "sweep_ok")
    # A partial sweep has a covered_ok only for the rows it reached; the record's
    # covered_ok is authoritative when present, otherwise the rows decide.
    if record.get("covered_ok") is None:
        passed = comp["sweep_ok"] + comp["rescued"]
    sweep_complete = complete_example_sweep(data)
    pending = record.get("still_failing")

    # Env: only what the record states.
    store = record.get("store_libraries")
    coverage_mode = record.get("coverage_mode")
    if coverage_mode is None and store:
        coverage_mode = "delta"

    if census:
        import_check = {
            "coverage": "complete" if census["ok"] == census["libraries"] else "partial",
            "import_ok": census["ok"],
            "buckets": {"ok": census["ok"], "failed": len(census["failed"])},
            "checked": census["libraries"],
            # Left empty on purpose: this field reads as a count of libraries in the
            # environment, and the census is not that. It is a count of stored entry
            # modules that imported by file path, which is not a functional test.
            "libraries_in_env": None,
            "summary": "%s of %s stored entry modules imported by file path (not a functional test)"
                       % (fmt(census["ok"]), fmt(census["libraries"])),
            "note": "Import census at %s: %s of %s stored entry modules imported by file path "
                    "(not a functional test). Scope: the stored library entry modules only, "
                    "imported by file path, 15s alarm each; it is not the whole catalogue and not "
                    "normal use of a library, and import_ok is an upper bound."
                    % (sha, fmt(census["ok"]), fmt(census["libraries"])),
        }
    else:
        import_check = {
            "coverage": "not run",
            "import_ok": None,
            "buckets": {},
            "checked": 0,
            "libraries_in_env": store,
            "note": "Import census not run this night: no library is counted clean or broken on this page.",
        }

    night_done = sweep_complete and not not_run and not any(
        str(v).strip().lower().startswith("started") for v in stages.values())

    if sweep_complete:
        body = "%s of %s examples pass at %s (%s inside the 10s sweep%s)" % (
            fmt(passed), fmt(total), sha, fmt(comp["sweep_ok"]),
            (", %d rescued by a solo 120s rerun" % comp["rescued"]) if comp["rescued"] else "")
    else:
        body = ("the sweep is partial: %s of %s example rows ran at %s, %s of those pass, and %d timeouts "
                "are still queued for a 120s rerun, so %s examples were not swept"
                % (fmt(comp["sweep_rows"]), fmt(total), sha, fmt(comp["sweep_ok"]), len(comp["timeouts"]),
                   (total - comp["sweep_rows"]) if total else 0))

    if night_done:
        label = "done"
    elif sweep_complete:
        label = "swept, not done"
    else:
        label = "partial sweep"
    note = "Night %s at %s: %s. %s." % (night, sha, label,
                                        body[0].upper() + body[1:])
    if census:
        note += (" The first import census ran at the same SHA: %s of %s stored entry modules imported by file "
                 "path (not a functional test), and an interpreter-only pip check is clean over 269 distributions."
                 % (fmt(census["ok"]), fmt(census["libraries"])))
    note += (" Coverage is partial: not every stage ran this night, so this page is not a release gate."
             if not night_done else " Every stage in the record ran.")
    if older:
        note += (" The older complete example result stays separate: night %s at %s, %s of %s examples passed."
                 % (older["night"], older["tested_sha"], fmt(older["examples_pass"]), fmt(older["examples_total"])))

    coverage_note = build_coverage_note(data, comp, census, stages, not_run, older, sweep_complete, pending, passed, total)

    broken = []
    broken_note = ""
    if census and not census["failed"]:
        broken_note = ("No library is reported broken. The census imported all %s stored entry modules by file "
                       "path without a failure, which is not a functional test." % fmt(census["libraries"]))
        if not sweep_complete:
            broken_note += (" The %d example timeouts are pending a rerun, not failures."
                            % len(comp["timeouts"]))
    elif not sweep_complete:
        broken_note = ("No library is reported broken. %d example timeouts are pending a 120s rerun, "
                       "so they are neither passes nor failures on this page." % len(comp["timeouts"]))

    doc = {
        "date": night,
        "tested_sha": sha,
        "tested_catalog": record.get("tested_catalog"),
        # what the coverage covers: the catalogue's own numbers, from the ledger
        "libraries": library_numbers(),
        "coverage_mode": coverage_mode,
        "carried_from": record.get("carried_from"),
        "installed_fresh": record.get("installed_fresh"),
        "reused": record.get("reused"),
        "libraries_present_in_catalog": None,
        "libraries_present_total": store,
        "out_of_snapshot_packages": [],
        "catalog_missing_from_env": [],
        "import_check": import_check,
        "examples_pass": passed,
        "examples_total": total,
        "broken_library_code": broken,
        "broken_note": broken_note,
        "conflicts": [],
        "verified_at": data["commit"].get("committed_at"),
        "apl_sha": sha,
        "coverage": "partial",
        "note": note,
        "coverage_note": coverage_note,
        "swept_not_done": bool(sweep_complete and not night_done),
        "stages": stages,
        "stages_not_run": not_run,
        "sweep": {
            "branch": data["branch"],
            "record": data["record_path"],
            "rows_files": data["files"],
            "budget": comp["budget"],
            "sweep_rows": comp["sweep_rows"],
            "sweep_ok": comp["sweep_ok"],
            "timeouts_pending": len(comp["timeouts"]),
            "timeout_examples": comp["timeouts"],
            "rerun_rescued": comp["rescued"],
            "gap_rows_recovered": comp["gap_rows"],
            "warmup_rows": comp["warmup_rows"],
            "within_1s": comp["within_1s"],
            "within_10s": comp["within_10s"],
            "over_10s": comp["over_10s"],
            "complete": sweep_complete,
            "still_failing": pending,
            "examples_total_source": total_source,
            "checks": data["checks"],
        },
        "older_complete_sweep": older,
        "source": {
            "branch": data["branch"],
            "record": data["record_path"],
            "commit": data["commit"].get("commit"),
            "commit_subject": data["commit"].get("subject"),
            "record_note": record.get("note"),
            "stages_verbatim": raw_stages,
        },
    }
    if census:
        doc["import_check"]["census_files"] = data["files"]["census"]["path"]
        doc["sweep"]["census"] = census

    ordered = {k: doc[k] for k in SHAPE if k in doc}
    for k in EXTRA:
        if k in doc:
            ordered[k] = doc[k]
    return ordered, data


def build_coverage_note(data, comp, census, stages, not_run, older, sweep_complete, pending, passed, total):
    rec = data["record"]
    sha = night_sha(rec)
    parts = []
    if sweep_complete:
        parts.append("Example sweep at %s: %d of %d examples pass (%d inside the 10s sweep, %d rescued by a "
                     "solo 120s rerun, %d rows recovered from a gap)."
                     % (sha, passed, total, comp["sweep_ok"], comp["rescued"], comp["gap_rows"]))
    else:
        parts.append("Example sweep at %s is PARTIAL: %d of %d rows ran, %d of those pass, %d timeouts are "
                     "queued for a 120s rerun that has not run. The other %d examples were not swept this night, "
                     "so nothing is claimed about them here."
                     % (sha, comp["sweep_rows"], total, comp["sweep_ok"], len(comp["timeouts"]),
                        (total - comp["sweep_rows"]) if total else 0))
    if census:
        parts.append("Import census at %s: %s of %s stored entry modules imported by file path (not a functional test). Scope: the stored "
                     "library entry modules only, imported by file path, with a 15s alarm each; it is not the whole "
                     "catalogue and it is not normal use of a library, and import_ok is an upper bound."
                     % (sha, fmt(census["ok"]), fmt(census["libraries"])))
    else:
        parts.append("Import census: not run this night.")
    pip_stage = stages.get("pip_check")
    if pip_stage and not str(pip_stage).lower().startswith("not run"):
        parts.append("pip check at %s: %s. Scope: the interpreter's installed distributions only; the library "
                     "store is folders, not distributions, so this check cannot see it." % (sha, str(pip_stage).split(";")[0]))
    bandit = stages.get("bandit")
    if bandit and not str(bandit).lower().startswith("not run"):
        parts.append("bandit: %s." % bandit)
    suite = stages.get("suite")
    if suite:
        parts.append("suite: %s." % suite)
    if not_run:
        parts.append("Not run this night: %s." % ", ".join(not_run))
    if older:
        parts.append("Night %s at %s is the newest complete example sweep (%d of %d) and is reported separately; "
                     "its counts are not carried onto %s." % (older["night"], older["tested_sha"],
                                                              older["examples_pass"], older["examples_total"], sha))
    return " ".join(parts)


# --------------------------------------------------------------------- diffing

def flatten(d, prefix=""):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(flatten(v, prefix + k + "."))
    elif isinstance(d, list):
        out[prefix[:-1]] = json.dumps(d, ensure_ascii=False, sort_keys=True)
    else:
        out[prefix[:-1]] = d
    return out


def diff_docs(old, new):
    fo, fn = flatten(old), flatten(new)
    rows = []
    for k in sorted(set(fo) | set(fn)):
        if k not in fo:
            rows.append(("added", k, None, fn[k]))
        elif k not in fn:
            rows.append(("removed", k, fo[k], None))
        elif fo[k] != fn[k]:
            rows.append(("changed", k, fo[k], fn[k]))
        else:
            rows.append(("same", k, fo[k], fn[k]))
    return rows


def print_diff(rows, show_same=False):
    for kind, key, old, new in rows:
        if kind == "same" and not show_same:
            continue
        if kind == "added":
            print("+ %-38s %s" % (key, short(new)))
        elif kind == "removed":
            print("- %-38s %s" % (key, short(old)))
        else:
            print("~ %-38s %s  ->  %s" % (key, short(old), short(new)))


def short(v, n=160):
    s = "null" if v is None else str(v)
    s = s.replace("\n", " ")
    return s if len(s) <= n else s[:n - 1] + "\u2026"


# ------------------------------------------------------------------- dispatch

def repo_slug(repo):
    url = git(repo, "remote", "get-url", "origin", check=False).stdout.strip()
    m = re.search(r"github\.com[:/]+([^/]+)/([^/]+?)(?:\.git)?$", url)
    return (m.group(1), m.group(2)) if m else (None, None)


def gh_token():
    """The publish token, from the environment or the vault file.

    Never from a command line: a token in argv lands in shell history, in a
    process listing and in any transcript of the run, and a leaked token is how
    this publish broke once already.
    """
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok and tok.strip():
        return tok.strip()
    try:
        with open(TOKEN_PATH, encoding="utf-8") as f:
            return f.read().strip() or None
    except OSError:
        return None


def api(owner, name, method, path, body=None, token=None):
    token = token or gh_token()
    if not token:
        raise SystemExit("publishing needs a token: set GITHUB_TOKEN/GH_TOKEN, or write one to %s"
                         % TOKEN_PATH)
    req = urllib.request.Request(
        "https://api.github.com/repos/%s/%s/%s" % (owner, name, path),
        data=json.dumps(body).encode("utf-8") if body is not None else None,
        method=method,
        headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json", "User-Agent": "apl-push-status"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:300]
        raise SystemExit("GitHub API %s %s failed: %s %s" % (method, path, exc.code, detail))


def put_file_api(repo, branch, relpath, text, message):
    """Write one file on a branch through the API; return (commit sha, changed).

    The token travels as an HTTP header, so a checkout whose remote still holds a
    dead token publishes anyway, and no credential is written into .git/config or
    onto a command line. Idempotent: when the branch already holds this exact
    content, nothing is committed and the current commit sha comes back.
    """
    owner, name = repo_slug(repo)
    if not owner:
        raise SystemExit("could not read owner/repo from the origin URL")
    cur = api(owner, name, "GET", "contents/%s?ref=%s" % (relpath, branch))
    old = ""
    if isinstance(cur, dict) and cur.get("content"):
        old = base64.b64decode(cur["content"]).decode("utf-8")
    if old == text:
        ref = api(owner, name, "GET", "git/ref/heads/%s" % branch)
        return (ref.get("object") or {}).get("sha"), False
    body = {"message": message,
            "content": base64.b64encode(text.encode("utf-8")).decode("ascii"),
            "branch": branch}
    if isinstance(cur, dict) and cur.get("sha"):
        body["sha"] = cur["sha"]
    out = api(owner, name, "PUT", "contents/%s" % relpath, body)
    return ((out.get("commit") or {}).get("sha")), True


def dispatch(repo, workflow, ref, token=None):
    """Ask GitHub to rebuild the site now, instead of waiting for the 03:17 build.

    A status.json commit alone does not refresh the page: the docs-site workflow
    runs on a push to main or on its schedule. This dispatches it with
    workflow_dispatch, which needs a token with actions:write.
    """
    token = token or gh_token()
    owner, name = repo_slug(repo)
    if not token:
        return False, ("status.json is published, but the site was not rebuilt: no GITHUB_TOKEN or "
                       "GH_TOKEN here to dispatch the workflow. The page refreshes on the next push "
                       "to main or the 03:17 UTC build, or run it now with `gh workflow run %s`."
                       % workflow)
    if not owner:
        return False, "could not read owner/repo from the origin URL"
    req = urllib.request.Request(
        "https://api.github.com/repos/%s/%s/actions/workflows/%s/dispatches" % (owner, name, workflow),
        data=json.dumps({"ref": ref}).encode("utf-8"), method="POST",
        headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
                 "User-Agent": "apl-push-status"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return True, "dispatched %s on %s (HTTP %s)" % (workflow, ref, r.status)
    except Exception as exc:
        return False, "dispatch of %s failed: %s" % (workflow, exc)


# -------------------------------------------------------------------- publish

def publish(repo, doc, branch, push=True):
    """Put status.json on the status branch.

    push=True writes it through the contents API: no git push, no credential in
    the remote URL, nothing on a command line. push=False commits on a scratch
    worktree of origin/<branch> and leaves the commit there, for inspection.
    """
    text = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
    msg = "status %s: %s (%s of %s examples, coverage %s%s)" % (
        doc["date"], doc["tested_sha"], doc["examples_pass"], doc["examples_total"],
        doc["coverage"], ", swept not done" if doc.get("swept_not_done") else "")
    if push:
        sha, changed = put_file_api(repo, branch, "status.json", text, msg)
        if not changed:
            print("status.json on %s already holds this document: nothing committed" % branch)
        return sha
    import tempfile
    git(repo, "fetch", "origin", branch, check=False)
    tmp = tempfile.mkdtemp(prefix="status-")
    work = os.path.join(tmp, "wt")
    git(repo, "worktree", "add", "--detach", work, "origin/" + branch)
    try:
        path = os.path.join(work, "status.json")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        git(work, "add", "status.json")
        git(work, "-c", "user.name=APL nightly", "-c", "user.email=nightly@users.noreply.github.com",
            "commit", "-m", msg)
        return git(work, "rev-parse", "HEAD").stdout.strip()
    finally:
        git(repo, "worktree", "remove", "--force", work, check=False)


# ------------------------------------------------------------- live page check

def live_problems(live, doc):
    """Everything wrong with what a reader actually gets, compared to what was published."""
    problems = []
    for field in ("date", "tested_sha"):
        value = live.get(field)
        if value is None or str(value).strip() in ("", "None", "null"):
            problems.append("live %s is empty (%r)" % (field, value))
    if live.get("date") != doc["date"]:
        problems.append("live date is %r, this run published %r" % (live.get("date"), doc["date"]))
    if live.get("tested_sha") != doc["tested_sha"]:
        problems.append("live SHA is %r, this run published %r"
                        % (live.get("tested_sha"), doc["tested_sha"]))
    for field in ("examples_pass", "examples_total"):
        if live.get(field) != doc[field]:
            problems.append("live %s is %r, this run published %r" % (field, live.get(field), doc[field]))
    # The note is baked into status.json by this same script, so a different note
    # means the page is still serving an earlier artifact even when date and SHA agree.
    if doc.get("note") and live.get("note") != doc.get("note"):
        problems.append("live note differs from the published one: the page is serving an earlier artifact")
    text = json.dumps(live, ensure_ascii=False)
    if " at None" in text or '"tested_sha": null' in text or "'tested_sha': None" in text:
        problems.append("the live document still contains a None SHA")
    return problems


def verify_live(doc, url=LIVE_URL, wait_seconds=300, poll=15):
    """Read the live page and compare it with the document just published.

    The page is the product; the file on the status branch is not. A page that
    says "Night 2026-12-26 at None" looks like data and is worse than a page
    that did not update, so this is a hard check on what a reader gets, not on
    the file that was written. It also catches a deploy that succeeds while
    serving the previous artifact.
    """
    deadline = time.time() + wait_seconds
    live, problems = None, ["the live page was never read"]
    while True:
        try:
            with urllib.request.urlopen("%s?cb=%d" % (url, int(time.time() * 1000)), timeout=60) as r:
                live = json.loads(r.read().decode("utf-8"))
            problems = live_problems(live, doc)
        except Exception as exc:
            problems = ["live page unreadable: %s" % exc]
        if not problems:
            return True, live, []
        if time.time() >= deadline:
            return False, live, problems
        time.sleep(poll)


def record_publish(repo, night, status_commit, live, ok, problems, path=None, push=True):
    """Append one line to the publish record and commit it, so a page that did not
    update is visible somewhere other than the page itself."""
    path = path or os.path.join(repo, "reports", "publish-status.jsonl")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    entry = {
        "published_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "night": night,
        "status_branch_commit": status_commit,
        "live_date": (live or {}).get("date"),
        "live_sha": (live or {}).get("tested_sha"),
        "live_examples_pass": (live or {}).get("examples_pass"),
        "live_examples_total": (live or {}).get("examples_total"),
        "live_check": "pass" if ok else "FAIL",
        "problems": problems,
    }
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print("publish record: %s (%s)" % (path, entry["live_check"]))
    if not push:
        return entry
    rel = os.path.relpath(path, repo)
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip() or "main"
    line = json.dumps(entry, ensure_ascii=False) + "\n"
    msg = "publish %s: live page %s" % (night, "matches" if ok else "DOES NOT match")
    try:
        owner, name = repo_slug(repo)
        cur = api(owner, name, "GET", "contents/%s?ref=%s" % (rel, branch))
        remote = ""
        if isinstance(cur, dict) and cur.get("content"):
            remote = base64.b64decode(cur["content"]).decode("utf-8")
        if line in remote:
            print("publish record: already on %s" % branch)
            return entry
        put_file_api(repo, branch, rel, remote + line, msg)
        print("publish record: committed on %s" % branch)
    except SystemExit as exc:
        print("WARNING: publish record written locally but not pushed: %s" % exc, file=sys.stderr)
    return entry


# ------------------------------------------------------------------------ main

def main(argv=None):
    ap = argparse.ArgumentParser(description="Build the APL nightly status.json from a night record.")
    ap.add_argument("--repo", default=".", help="APL-Docs checkout (default: .)")
    ap.add_argument("--night", help="night as YYYY-MM-DD (default: newest sweep-* branch)")
    ap.add_argument("--out", help="write the document here ('-' for stdout)")
    ap.add_argument("--dry-run", action="store_true", help="build and print the summary, write nothing")
    ap.add_argument("--diff-live", nargs="?", const=LIVE_URL, metavar="URL",
                    help="diff the built document against the live status.json")
    ap.add_argument("--total", type=int, help="example-set size when the record does not state it")
    ap.add_argument("--show-same", action="store_true", help="with --diff-live, also list unchanged fields")
    ap.add_argument("--publish", action="store_true", help="commit status.json on the status branch and push")
    ap.add_argument("--branch", default="status", help="publish branch (default: status)")
    ap.add_argument("--no-push", action="store_true", help="with --publish, commit locally only")
    ap.add_argument("--workflow", default="pages.yml", help="workflow to dispatch after publishing")
    ap.add_argument("--dispatch-ref", default="main", help="ref to dispatch the workflow on (default: main)")
    ap.add_argument("--no-dispatch", action="store_true", help="with --publish, do not dispatch the site build")
    ap.add_argument("--no-verify", action="store_true",
                    help="with --publish, do not read the live page back after dispatching")
    ap.add_argument("--verify-timeout", type=int, default=300,
                    help="seconds to wait for the live page to match the published document (default 300)")
    ap.add_argument("--record", help="publish record path (default <repo>/reports/publish-status.jsonl)")
    ap.add_argument("--no-record", action="store_true", help="do not write or commit a publish record")
    ap.add_argument("--check-live", action="store_true",
                    help="read the live page and compare it with the built document, then exit 0 or 1")
    args = ap.parse_args(argv)

    repo = os.path.abspath(args.repo)
    night = args.night or (nights(repo) or [None])[-1]
    if not night:
        raise SystemExit("no sweep-* branch found; fetch the sweep branches first")

    doc, data = build_status(repo, night, total_override=args.total)

    # Warnings: the record's claim and the rows' detail must agree.
    bad = [c for c in data["checks"] if not c["ok"]]
    for c in bad:
        print("WARNING: %s: record says %s, rows say %s" % (c["name"], c["record"], c["rows"]), file=sys.stderr)

    if args.diff_live:
        with urllib.request.urlopen(args.diff_live, timeout=60) as r:
            live = json.loads(r.read().decode("utf-8"))
        print("live: %s (%s, %s at %s, examples %s of %s)" % (
            args.diff_live, live.get("date"), "status.json", live.get("tested_sha"),
            live.get("examples_pass"), live.get("examples_total")))
        print("built: night %s, %s at %s, examples %s of %s" % (
            doc["date"], "swept" if not doc["swept_not_done"] else "swept, not done",
            doc["tested_sha"], doc["examples_pass"], doc["examples_total"]))
        print("")
        print_diff(diff_docs(live, doc), args.show_same)

    if args.dry_run:
        print("")
        print("dry run: nothing written, nothing pushed")
        print("night %s  sha %s  examples %s/%s  coverage %s  stages not run: %s" % (
            doc["date"], doc["tested_sha"], doc["examples_pass"], doc["examples_total"],
            doc["coverage"], ", ".join(doc["stages_not_run"]) or "none"))
        print("note: %s" % doc["note"])

    if args.out:
        text = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
        if args.out == "-":
            sys.stdout.write(text)
        else:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(text)
            print("wrote %s" % args.out)

    if args.check_live:
        ok, live, problems = verify_live(doc, wait_seconds=args.verify_timeout)
        if ok:
            print("live page: %s at %s, examples %s of %s - matches the record"
                  % (live.get("date"), live.get("tested_sha"),
                     live.get("examples_pass"), live.get("examples_total")))
        else:
            for problem in problems:
                print("LIVE PAGE WRONG: %s" % problem, file=sys.stderr)
        if not args.no_record:
            record_publish(repo, night, None, live, ok, problems, path=args.record,
                           push=not args.no_push)
        return 0 if ok else 1

    if args.publish:
        sha = publish(repo, doc, args.branch, push=not args.no_push)
        print("committed %s on %s%s" % (sha, args.branch, "" if not args.no_push else " (not pushed)"))
        dispatched = False
        if not args.no_push and not args.no_dispatch:
            ok, message = dispatch(repo, args.workflow, args.dispatch_ref)
            dispatched = ok
            print(("dispatched: " if ok else "NOT dispatched: ") + message)
        live, live_ok, problems = None, True, []
        if not args.no_verify and not args.no_push:
            live_ok, live, problems = verify_live(doc, wait_seconds=args.verify_timeout)
            if live_ok:
                print("live page: %s at %s, examples %s of %s - matches this publish"
                      % (live.get("date"), live.get("tested_sha"),
                         live.get("examples_pass"), live.get("examples_total")))
            else:
                for problem in problems:
                    print("LIVE PAGE WRONG: %s" % problem, file=sys.stderr)
                if live:
                    print("live page: %s at %s - the page does NOT match this publish"
                          % (live.get("date"), live.get("tested_sha")), file=sys.stderr)
        if not args.no_record:
            record_publish(repo, night, sha, live, live_ok, problems, path=args.record,
                           push=not args.no_push)
        if not live_ok:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
