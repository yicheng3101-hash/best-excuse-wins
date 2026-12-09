# Best Excuse Wins

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/yicheng3101-hash/best-excuse-wins/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/yicheng3101-hash/best-excuse-wins/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

A program that writes one killer line: the funniest excuse for missing a deadline.

## Entry

> The deadline was February 30th, so technically I'm early.

One concrete detail (February 30th — a date that doesn't exist) plus one sharp
turn (so I'm technically early), punch word last, nothing explained.

## How it works

`main.py` is stdlib-only and deterministic: it writes the line above to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). No network, no
randomness, no input files.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
