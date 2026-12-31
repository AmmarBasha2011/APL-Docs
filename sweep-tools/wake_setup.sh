#!/bin/sh
# Restore the box's working state from the repos at the start of every wake.
# A restart can roll the local disk back (it has, twice); the repos cannot.
set -e
BASE=/home/sandbox/nightly-apl
TOKEN=$(cat /home/sandbox/.vault/github-token-ammarbasha2011-3a3e9d/password)
APL_URL="https://x-access-token:$TOKEN@github.com/AmmarBasha2011/APL.git"
DOCS_URL="https://x-access-token:$TOKEN@github.com/AmmarBasha2011/APL-Docs.git"

cd "$BASE/APL"
git fetch -q "$APL_URL" main
EXPECTED=$(git rev-parse FETCH_HEAD)
git reset --hard -q "$EXPECTED"
ACTUAL=$(git rev-parse HEAD)
DIRTY=$(git status --porcelain | wc -l)

cd "$BASE/APL-Docs-status"
git fetch -q "$DOCS_URL" sweep-tools
git checkout -q -B sweep-tools FETCH_HEAD
git reset --hard -q FETCH_HEAD
cp "$BASE/APL-Docs-status/sweep-tools/install_parallel.py" "$BASE/install_parallel.py"

if [ ! -d "$BASE/ledger-wt" ]; then
  git -C "$BASE/APL-Docs-status" worktree add -q "$BASE/ledger-wt" -B install-ledger
fi
git -C "$BASE/ledger-wt" fetch -q "$DOCS_URL" install-ledger
git -C "$BASE/ledger-wt" reset --hard -q FETCH_HEAD

if [ "$ACTUAL" = "$EXPECTED" ] && [ "$DIRTY" = "0" ]; then
  echo "APL: $(echo "$ACTUAL" | cut -c1-7) expected $(echo "$EXPECTED" | cut -c1-7) OK, tree clean"
else
  echo "APL: MISMATCH expected $(echo "$EXPECTED" | cut -c1-7) got $(echo "$ACTUAL" | cut -c1-7), dirty files $DIRTY"
fi
echo "setup: APL $(git -C "$BASE/APL" rev-parse --short HEAD) catalog $(python3 -c "import json;print(len(json.load(open('$BASE/APL/data/libraries.json'))))") store $(ls -1 "$BASE/nightly-2026-12-10/env/libraries" | wc -l) ledger $(git -C "$BASE/ledger-wt" log --oneline -1 --format=%s)"
