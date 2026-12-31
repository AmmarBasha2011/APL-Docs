# Sandbox restarts and what was running

Recorded because the box keeps coming back from a snapshot older than the work
that was in flight, and a table beats a feeling.

| when (EET) | what was running just before | store before -> after | memory peak seen |
| --- | --- | --- | --- |
| 04:58 | 6-worker install window, PER=85, several torch-sized deps | 7,066 -> 7,017 | not sampled |
| 05:15 | 6-worker install window | ~7,028 -> 7,017 | not sampled |
| 06:56 | solo repair slot (ema_pytorch, 97s) | 7,127 -> 7,017 | not sampled |
| 07:13 | 6-worker gap window | home dir briefly missing, recovered | not sampled |
| 07:18 | gap window + solo repair (zfit) | 7,104 -> 7,030 | not sampled |

Boot at 07:19 confirmed by uptime 4 minutes at 07:23.

## Memory, measured rather than assumed

- Box: 1,992 MB total, no swap; kernel cmdline carries runch.memory_max=2147483648 (2 GiB).
- 6-worker install window: peak 912 MB used of 1,992.
- Solo heavy repair: peak 343 MB.
- No OOM kill lines in dmesg; the two "oom" matches are the kernel command line.

So memory did not approach the ceiling in the windows sampled, and the restarts
are not explained by an OOM kill on this evidence. What the timings do show is
that each restart lands between runs, not inside one: the box comes back from a
saved snapshot, and the snapshot can lag the finished run by tens of minutes,
which is why a window that landed six libraries can come back undone.

What survives: anything pushed (APL main, sweep-tools, the install-ledger branch).
What does not: the library store, which lives only on this disk.
