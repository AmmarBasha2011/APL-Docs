# Restarts and the mistakes that cost a run

## 2027-01-02, the rerun file went up under the wrong name

`sweep-2027-01-01-rerun.jsonl` was uploaded under that name, but
`tools/push_status.py` looks for `sweep/<night>/rerun.jsonl`. The record therefore
claimed 5 timeouts still queued while the rerun file sat next to it, and the built
document said 2,003 of 2,008 pass instead of 2,008.

Fix: write the rerun locally as `reports/rerun-<night>.jsonl`, which
`upload_rows.py` maps to `rerun.jsonl`. Before publishing, compare the built
document's `examples_pass` against the rows file; that is the number that would
have gone out wrong.
