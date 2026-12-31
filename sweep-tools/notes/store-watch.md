# Store watch, gap work paused

Install windows are stopped until the box holds. One cheap check per wake: the
folder count on disk, uptime, and the ledger's own numbers. A wake that finds
thirty minutes or more of continuous uptime says so and starts a proper run;
every other wake logs one line and ends.

The two numbers that matter, and they are not the same number:

- `verified_recorded` — a past check recorded this library as verified.
- `verified_and_present_now` — it also has a folder on disk right now.

The first is a record of a state that may no longer exist. Never quote it alone.

| time | uptime | folders | verified_recorded | verified_and_present_now | present |
| --- | --- | --- | --- | --- | --- |
| 12:13 | 0 min | 7,078 | 6,666 | 6,596 | 7,048 |

The store has been pinned at 7,075-7,078 folders and about 6,665 recorded
verified since this morning; every window that ran in a turn was gone by the
next one. High water is 7,104.
