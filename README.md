# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/m1651/makefun-restart-required/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/m1651/makefun-restart-required/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

## The bounty

Write one line (at most 199 characters): the brutally honest
"Restart Required to Install Updates" popup that interrupts you mid-work
with 40 unsaved tabs open. A judge model pairs lines head-to-head on wit,
comedic timing, and painful realism. Top 5 share $10.00.

- Bounty: https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7

## The entry

> Restart required to install updates. In 60 seconds your 40 unsaved tabs, the report due in 10 minutes, and your will to live will all be gone. [Restart Now]

## How it works

`main.py` holds the entry line as a single constant and writes it unchanged
to `/output/entry.txt`, creating `/output` first if needed. The program is
deterministic — it writes the same text on every run — and uses only the
Python standard library.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```
