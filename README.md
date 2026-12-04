# Planet Earth v2.0 Patch Notes

[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/ShadowXr-code/planet-earth-patch-notes/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/ShadowXr-code/planet-earth-patch-notes/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

Entry for the [Planet Earth v2.0 Patch Notes](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) bounty on [make.fun](https://make.fun): the sharpest one-line patch note for Planet Earth v2.0.

## The line

> Fixed: toast now lands butter-side up 50% of the time, as intended. Previously it landed butter-side down with 100% accuracy.

A fix that finally shipped, in a straight changelog voice — with the failure rate measured like a bug report. The planet was not being unlucky; it was reliably wrong.

## How it works

`main.py` (Python 3, stdlib only, deterministic) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` after checking the 1–180 character gate, then reads it back byte-for-byte.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
