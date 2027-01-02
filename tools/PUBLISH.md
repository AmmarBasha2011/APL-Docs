# Publishing the nightly status page

The nightly writes a per-night record on `sweep-<night>` and nothing else. The
page reads `status.json` from the `status` branch. `tools/push_status.py` is the
only thing that turns one into the other.

## The one command a credentialled environment runs

    git -C <APL-Docs checkout> fetch origin '+refs/heads/*:refs/remotes/origin/*' \
      && python3 tools/push_status.py --night <YYYY-MM-DD> --publish

That is the whole publish: it reads `sweep-<night>/night.json` plus
`rows/warmup/rerun/gaps/census.jsonl`, cross-checks the record against the rows,
builds the `status.json` shape the page reads, commits it on the `status` branch,
pushes, and dispatches the `docs-site` workflow so the page is rebuilt in the
same run instead of waiting for the next push to `main` or the 03:17 UTC build.

No token on the command line. The script reads it from `GITHUB_TOKEN`/`GH_TOKEN`
or from the vault file at `APL_GH_TOKEN_FILE` (default
`/home/sandbox/.vault/github-token-ammarbasha2011-3a3e9d/password`) and sends it
as an HTTP header to the contents API. It does not `git push`, so a checkout
whose remote still holds a dead token publishes anyway, and no credential is
written into `.git/config`, into shell history or into a process listing. Never
paste a token into an argument: that is a leaked token.

Re-publishing the same night is a no-op: when `status.json` on the branch already
holds the document, nothing is committed and the run goes straight to the
dispatch and the live check.

Flags worth knowing:

* `--night YYYY-MM-DD` - defaults to the newest `sweep-*` branch.
* `--out PATH` - write the document without publishing (`-` for stdout).
* `--diff-live` - print a field-by-field diff against the live page before you
  push anything. This is the check that the page is what the record says.
* `--publish --no-push` - commit locally only.
* `--no-dispatch` - publish without asking GitHub to rebuild the page.
* `--workflow NAME` / `--dispatch-ref REF` - dispatch a different workflow or ref.

Requirements: a token with repository write access and `actions:write`, in the
environment or in the vault file. Without one the script says exactly which half
did not happen; nothing is written to `status` and the page keeps the last good
file. The remote's own credential is never used and never needed.

## If it cannot publish, the page must not change

A run that cannot push writes nothing. `--publish` builds the document, commits
it on a scratch worktree of `origin/status`, pushes, and only then dispatches; if
the push fails the branch is untouched and the page keeps serving the last good
`status.json`. Never write a partial or half-filled file to `status`: a partial
file is worse than a stale one, because the page cannot tell the difference.

## The branch can drift, and the diff is how you see it

Publishing from a lane's own clone means the branch can fall behind what the
converter would produce from tonight's record. Before publishing, and any time
the page looks stale:

    python3 tools/push_status.py --night <YYYY-MM-DD> --diff-live

Zero changed fields means the branch already holds exactly what the converter
builds for that night. Anything else is drift: publish, or say which fields
differ. `--diff-live` reads the live URL, so it compares against what readers
actually see, not against a local copy.

## After a publish

Read the fields back, not the page load: `date`, `tested_sha`, `examples_pass`,
`examples_total`, `coverage`, and the note. The deploy step itself can fail on
GitHub's side ("No artifacts named 'github-pages' were found for this workflow
run") even when the build succeeded; that needs a re-run of the failed deploy,
and the branch keeps the correct file meanwhile.

This is no longer a manual step. `--publish` reads the live page back after it
dispatches and fails loudly (exit 1) when the live `date` or `tested_sha` is
missing, is the string `None`, or does not match the document it just published;
that covers a deploy that succeeds while still serving the previous artifact.
`--check-live` runs the same comparison without publishing, and `--verify-timeout`
sets how long it waits for the rebuild (default 300s).

Every publish also appends a line to `reports/publish-status.jsonl` and commits
it: night, the status-branch commit, the live date and SHA read back, and
pass or FAIL with the reasons. The page must never be the only copy, so a page
that did not update is visible in the repository instead of looking like a night
that did not run.

## The night record's SHA key

`SHA_KEYS` in `tools/push_status.py` names the tested-SHA field once. The
record's key is `pinned_sha`; the reader also accepts the older `tested_sha` and
prints a warning naming the key it found, because a silently missing field once
put "Night 2026-12-26 at None" on the live page. Write `pinned_sha`.
