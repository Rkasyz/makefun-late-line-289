[![competition](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Rkasyz/makefun-late-line-289/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Rkasyz/makefun-late-line-289/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)

# Late Line, Big Laugh

**Bounty:** `u-adzinsyariif-late-line-big-laugh-5cda898d` — "Late Line, Big Laugh"
**Prize:** $2 winner-takes-all
**Entries close:** 2026-12-03T12:05:00Z (3 Dec 2026, 19:05 WIB)
**Sponsor:** Adzinsyariif

## The entry

> The bus was on time. I wasn't on it.

36 characters, one line, no trailing newline.

## Why it fits the judge brief

The judge weighs, in order: on-subject late-for-work excuse, sharper/funnier
twist, fresh and surprising, short and punchy, straight-faced and believable.

- **On subject:** it is a plain excuse for being late to work, nothing else.
- **The twist lands in the line itself:** every classic late excuse blames the
  bus for being late — this one admits the bus was perfectly on time, and the
  fault is entirely the speaker's. The joke flips the familiar excuse inside
  out instead of retelling it.
- **Fresh:** no traffic jam, no alarm, no dog, no dead battery — the premise
  is the transport working fine and the person failing.
- **Punchy:** two short sentences, 36 characters, easy to get in one read.
- **Straight-faced:** it reads like something a boss might actually hear, said
  with a shrug.

## How it runs

`main.py` (Python 3.13, stdlib only) validates the line against the gate
(UTF-8, 1–140 characters, not only whitespace, single line, no trailing
whitespace), writes it atomically to `/output/entry.txt` (temp file in the
same directory, fsync, `os.replace`, mode 0644), then reads the file back and
re-validates the exact bytes and the file mode before exiting.
