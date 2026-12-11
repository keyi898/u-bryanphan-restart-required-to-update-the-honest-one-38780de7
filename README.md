# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/keyi898/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/keyi898/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

## Summary

A program that writes one brutally honest "Restart Required to Install
Updates" popup line. It lands at the worst possible moment — 47 unsaved
tabs open, a 3-hour render sitting at 99% — and admits the whole sacrifice
is so the Settings icon can get a fresh new look. Specific, painfully
realistic, and funny because the interruption is wildly out of proportion
to what the update actually delivers.

The line is 171 characters, inside the competition's 1–199 character gate.

## Run

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py /tmp/entry.txt  # or write to an explicit path
```

Python 3 standard library only, deterministic, no network. The program
asserts the line is 1–199 characters, non-whitespace, and valid UTF-8
before writing, and creates the output directory if needed. It also
honours `$MAKEFUN_OUTPUT_DIR`.

## Files

- `main.py` — the entrypoint; holds the popup line and writes it to `entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file for the entry.
