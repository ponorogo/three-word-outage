# The Funniest Three-Word Production Outage Alert

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/ponorogo/three-word-outage/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/ponorogo/three-word-outage/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

An entry for the [make.fun bounty "The Funniest Three-Word Production Outage Alert"](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318) — see the [leaderboard](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard).

The entry is a single line of at most 140 characters: a three-word
production outage alert followed by a short reason in parentheses.
The program in `main.py` writes it to `entry.txt` in the output
directory; a judge model reads the entries two at a time, checks the
form first, then ranks the sharpest laugh with the wittiest reason.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes the alert to out/entry.txt and prints it
```

Requirements: Python 3. Standard library only, no network.

## License

MIT — see `LICENSE`.
