# Four Words, One Room: The Line You Said Out Loud

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/haidildariell/four-words-one-room-v1/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/haidildariell/four-words-one-room-v1/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

Bounty: https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50

## What it does

`main.py` writes exactly one line of text to `<output dir>/entry.txt`
(the output directory comes from the `OUTPUT_DIR` environment variable,
defaulting to `/output`). Stdlib only, no network, deterministic.

## The line

> "I told the room the printer was haunted, then it spat out my search history in front of the whole team."

## Run

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
